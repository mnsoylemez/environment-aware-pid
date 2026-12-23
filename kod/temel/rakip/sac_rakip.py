"""
rakip/sac_rakip.py — senaryo-tasarımcı SAC rakip (tek-adımlı MDP; traktorsim arazi-tasarımcı
deseni). Bölüm tek karardır → bootstrap yok: Q(s,a) doğrudan ödüle regresyon,
aktör Q − α·logπ'yi maksimize eder (α otomatik, hedef-entropi = −boyut).

Gözlem (6D, yuvarlanan istatistik): [son20 nominal-başarı oranı, son20 RMS ort.,
son20 çözülebilirlik oranı, son20 ödül ort., son aksiyonun μ'su, jen/jen_max].
Amaç: rakip "FOPID kaskadı şu an nerede kırılıyor"u görüp aramayı oraya taşısın.
Kaynak: traktorsim_belirsizlik (aynen; OBS_N=AKS_N=6 uyumlu).
"""
from __future__ import annotations
import math
import random
from collections import deque

import torch
import torch.nn as nn
import torch.nn.functional as F

OBS_N, AKS_N = 6, 6
LOG_STD_MIN, LOG_STD_MAX = -4.0, 1.5


def _mlp(gir, cik):
    return nn.Sequential(nn.Linear(gir, 128), nn.ReLU(),
                         nn.Linear(128, 128), nn.ReLU(), nn.Linear(128, cik))


class SacRakip:
    def __init__(self, lr=3e-4, cihaz="cpu"):
        self.dev = torch.device(cihaz)
        self.aktor = _mlp(OBS_N, 2 * AKS_N).to(self.dev)
        self.q1 = _mlp(OBS_N + AKS_N, 1).to(self.dev)
        self.q2 = _mlp(OBS_N + AKS_N, 1).to(self.dev)
        self.opt_a = torch.optim.Adam(self.aktor.parameters(), lr=lr)
        self.opt_q = torch.optim.Adam(list(self.q1.parameters()) + list(self.q2.parameters()), lr=lr)
        self.log_alpha = torch.tensor(math.log(0.2), requires_grad=True, device=self.dev)
        self.opt_al = torch.optim.Adam([self.log_alpha], lr=lr)
        self.hedef_H = -float(AKS_N)
        self.bellek: deque = deque(maxlen=20000)

    # ── politika ────────────────────────────────────────────────
    def _dagilim(self, obs_t):
        mu_ls = self.aktor(obs_t)
        mu, log_std = mu_ls[..., :AKS_N], mu_ls[..., AKS_N:]
        log_std = torch.clamp(log_std, LOG_STD_MIN, LOG_STD_MAX)
        return mu, log_std

    def aksiyon(self, obs, kesif=True):
        with torch.no_grad():
            o = torch.as_tensor(obs, dtype=torch.float32, device=self.dev)
            mu, log_std = self._dagilim(o)
            z = mu + torch.randn_like(mu) * log_std.exp() if kesif else mu
            return torch.tanh(z).cpu().numpy()

    def _ornekle_logp(self, obs_t):
        mu, log_std = self._dagilim(obs_t)
        std = log_std.exp()
        z = mu + torch.randn_like(mu) * std
        a = torch.tanh(z)
        logp = (-0.5 * ((z - mu) / std).pow(2) - log_std - 0.5 * math.log(2 * math.pi)).sum(-1)
        logp -= torch.log(1.0 - a.pow(2) + 1e-6).sum(-1)      # tanh düzeltmesi
        return a, logp

    # ── öğrenme ─────────────────────────────────────────────────
    def kaydet_gecis(self, obs, aks, odul):
        self.bellek.append((list(map(float, obs)), list(map(float, aks)), float(odul)))

    def guncelle(self, batch=128, tekrar=4):
        if len(self.bellek) < batch:
            return None
        son = None
        for _ in range(tekrar):
            grup = random.sample(self.bellek, batch)
            o = torch.tensor([g[0] for g in grup], dtype=torch.float32, device=self.dev)
            a = torch.tensor([g[1] for g in grup], dtype=torch.float32, device=self.dev)
            r = torch.tensor([g[2] for g in grup], dtype=torch.float32, device=self.dev)
            # kritik: tek-adım → hedef = r
            q_in = torch.cat([o, a], -1)
            k1 = F.mse_loss(self.q1(q_in).squeeze(-1), r)
            k2 = F.mse_loss(self.q2(q_in).squeeze(-1), r)
            self.opt_q.zero_grad(); (k1 + k2).backward(); self.opt_q.step()
            # aktör + alpha
            an, logp = self._ornekle_logp(o)
            q_min = torch.min(self.q1(torch.cat([o, an], -1)),
                              self.q2(torch.cat([o, an], -1))).squeeze(-1)
            alpha = self.log_alpha.exp().detach()
            kayip_a = (alpha * logp - q_min).mean()
            self.opt_a.zero_grad(); kayip_a.backward(); self.opt_a.step()
            kayip_al = -(self.log_alpha * (logp.detach() + self.hedef_H)).mean()
            self.opt_al.zero_grad(); kayip_al.backward(); self.opt_al.step()
            son = dict(q=float(q_min.mean()), alpha=float(alpha), logp=float(logp.mean()))
        return son

    # ── checkpoint ──────────────────────────────────────────────
    def kaydet(self, yol):
        torch.save({"aktor": self.aktor.state_dict(), "q1": self.q1.state_dict(),
                    "q2": self.q2.state_dict(), "log_alpha": self.log_alpha.detach().cpu()}, yol)

    def yukle(self, yol):
        ck = torch.load(yol, map_location=self.dev, weights_only=False)
        self.aktor.load_state_dict(ck["aktor"])
        self.q1.load_state_dict(ck["q1"]); self.q2.load_state_dict(ck["q2"])
        with torch.no_grad():
            self.log_alpha.copy_(ck["log_alpha"].to(self.dev))
