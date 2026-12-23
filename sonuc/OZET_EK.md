# E2–E7 özet (ozet_ek.py)

## E2 dizel

| kontrolcü | temiz | σ=0.005 | σ=0.01 | σ=0.02 | bozucu ISE | bozucu tepe | toparlanma | rampa J (alt→üst) | rampa J (üst→alt) |
|---|---|---|---|---|---|---|---|---|---|
| spsa_b | 3.980 | 4.827 | 7.553 | 8.015 | 0.0013 | 0.051 | 0.99 | 4.955 | 2.415 |
| spsa_c | 2.015 | 2.766 | 5.001 | 6.558 | 0.0022 | 0.052 | 1.33 | 5.930 | 7.355 |
| pso_b | 1.313 | 1.392 | 1.434 | 2.101 | 0.0038 | 0.067 | 1.68 | 5.066 | 5.560 |
| pso_c | 1.077 | 1.131 | 1.177 | 1.862 | 0.0036 | 0.064 | 1.63 | 5.720 | 5.971 |
| pso_b6 | 1.303 | 1.390 | 1.432 | 2.099 | 0.0038 | 0.067 | 1.68 | 5.071 | 5.561 |
| gs_egitim | 0.833 | 1.219 | 3.455 | 5.718 | 0.0023 | 0.048 | 1.24 | 5.718 | 5.710 |
| gs_izgara | 0.954 | 1.240 | 3.305 | 6.346 | 0.0022 | 0.046 | 1.11 | 5.982 | 6.168 |
- gürültü σ=0.005: pso_c|pso_b kazanç %+18.8 ± 5.0 GA [+15.8, +21.6] (+10/−0)
- gürültü σ=0.01: pso_c|pso_b kazanç %+18.0 ± 4.6 GA [+15.2, +20.6] (+10/−0)
- gürültü σ=0.02: pso_c|pso_b kazanç %+10.2 ± 16.6 GA [+0.2, +19.3] (+7/−3)
- bozucu ise: pso_c|pso_b %+4.7 ± 5.7 (+8/−2)
- bozucu tepe: pso_c|pso_b %+5.7 ± 3.2 (+10/−0)
- bozucu toparlanma: pso_c|pso_b %+2.9 ± 1.4 (+10/−0)
- değişen ortam alt_ust: J pso_c|pso_b %-12.9 ± 4.3 (+0/−10)
- değişen ortam ust_alt: J pso_c|pso_b %-7.4 ± 5.2 (+1/−9)
- değişen ortam yarim_alt_ust: J pso_c|pso_b %-63.6 ± 123.0 (+7/−3)
- değişen ortam yarim_ust_alt: J pso_c|pso_b %-185.1 ± 252.9 (+6/−4)
- ortam ölçüm hatası pso_c: ±5%: ortalama artış %+5.4, en kötü işaret %+14.2, ebeveyne göre kazanç %+6.5; ±10%: ortalama artış %+12.3, en kötü işaret %+25.9, ebeveyne göre kazanç %-3.0
- ortam ölçüm hatası spsa_c: ±5%: ortalama artış %+5.5, en kötü işaret %+21.4, ebeveyne göre kazanç %+37.2; ±10%: ortalama artış %+12.0, en kötü işaret %+44.6, ebeveyne göre kazanç %+25.6
- ortam ölçüm hatası gs_egitim: ±5%: ortalama artış %+15.2, en kötü işaret %+16.4; ±10%: ortalama artış %+30.5, en kötü işaret %+38.8
- ortam ölçüm hatası gs_izgara: ±5%: ortalama artış %+3.9, en kötü işaret %+6.9; ±10%: ortalama artış %+9.0, en kötü işaret %+21.6
- gürültülü amaçla eğitim (temiz ölçüm): SPSA 4.888 (temiz eğitim 3.980); PSO 1.351 (temiz eğitim 1.313)

## E2 isitici

| kontrolcü | temiz | σ=0.005 | σ=0.01 | σ=0.02 | bozucu ISE | bozucu tepe | toparlanma | rampa J (alt→üst) | rampa J (üst→alt) |
|---|---|---|---|---|---|---|---|---|---|
| spsa_b | 15.428 | 35.662 | 45.873 | 48.800 | 0.0319 | 0.071 | 15.18 | 44.277 | 44.899 |
| spsa_c | 13.351 | 32.371 | 45.795 | 49.098 | 0.0365 | 0.076 | 13.43 | 42.445 | 44.588 |
| pso_b | 11.899 | 25.760 | 45.000 | 47.815 | 0.0332 | 0.075 | 14.78 | 44.603 | 45.781 |
| pso_c | 11.580 | 25.994 | 45.784 | 48.195 | 0.0382 | 0.079 | 13.81 | 42.197 | 45.221 |
| pso_b6 | 11.898 | 25.626 | 45.000 | 47.815 | 0.0332 | 0.075 | 14.78 | 44.604 | 45.781 |
| gs_egitim | 7.656 | 44.227 | 48.093 | 52.728 | 0.0413 | 0.055 | 14.24 | 45.735 | 43.283 |
| gs_izgara | 8.875 | 44.161 | 47.815 | 52.486 | 0.0396 | 0.053 | 14.73 | 45.698 | 43.284 |
- gürültü σ=0.005: pso_c|pso_b kazanç %-2.1 ± 10.7 GA [-8.0, +4.5] (+4/−6)
- gürültü σ=0.01: pso_c|pso_b kazanç %-1.7 ± 0.5 GA [-2.0, -1.4] (+0/−10)
- gürültü σ=0.02: pso_c|pso_b kazanç %-0.8 ± 0.3 GA [-1.0, -0.6] (+0/−10)
- bozucu ise: pso_c|pso_b %-15.4 ± 5.2 (+0/−10)
- bozucu tepe: pso_c|pso_b %-5.6 ± 3.3 (+1/−9)
- bozucu toparlanma: pso_c|pso_b %+6.6 ± 2.6 (+10/−0)
- değişen ortam alt_ust: J pso_c|pso_b %+5.4 ± 1.5 (+10/−0)
- değişen ortam ust_alt: J pso_c|pso_b %+1.2 ± 2.2 (+9/−1)
- değişen ortam yarim_alt_ust: J pso_c|pso_b %+0.9 ± 0.3 (+10/−0)
- değişen ortam yarim_ust_alt: J pso_c|pso_b %-1.0 ± 0.3 (+0/−10)
- ortam ölçüm hatası pso_c: ±5%: ortalama artış %+0.8, en kötü işaret %+1.5, ebeveyne göre kazanç %+1.1; ±10%: ortalama artış %+2.9, en kötü işaret %+5.2, ebeveyne göre kazanç %-2.5
- ortam ölçüm hatası spsa_c: ±5%: ortalama artış %+2.2, en kötü işaret %+3.6, ebeveyne göre kazanç %+8.0; ±10%: ortalama artış %+5.0, en kötü işaret %+8.7, ebeveyne göre kazanç %+3.6
- ortam ölçüm hatası gs_egitim: ±5%: ortalama artış %+16.9, en kötü işaret %+28.3; ±10%: ortalama artış %+32.9, en kötü işaret %+42.8
- ortam ölçüm hatası gs_izgara: ±5%: ortalama artış %+7.9, en kötü işaret %+9.8; ±10%: ortalama artış %+24.7, en kötü işaret %+30.3
- gürültülü amaçla eğitim (temiz ölçüm): SPSA 25.457 (temiz eğitim 15.428); PSO 31.854 (temiz eğitim 11.899)

## E2 motor

| kontrolcü | temiz | σ=0.005 | σ=0.01 | σ=0.02 | bozucu ISE | bozucu tepe | toparlanma | rampa J (alt→üst) | rampa J (üst→alt) |
|---|---|---|---|---|---|---|---|---|---|
| spsa_b | 0.207 | 0.236 | 0.565 | 2.491 | 0.0024 | 0.115 | 0.54 | 0.206 | 0.211 |
| spsa_c | 0.206 | 0.234 | 0.563 | 2.496 | 0.0024 | 0.114 | 0.55 | 0.207 | 0.204 |
| pso_b | 0.019 | 0.039 | 2.528 | 2.706 | 0.0008 | 0.018 | 0.00 | 0.019 | 0.019 |
| pso_c | 0.019 | 0.039 | 2.528 | 2.706 | 0.0008 | 0.018 | 0.00 | 0.019 | 0.019 |
| pso_b6 | 0.019 | 0.039 | 2.528 | 2.706 | 0.0008 | 0.018 | 0.00 | 0.019 | 0.019 |
| gs_egitim | 0.019 | 0.039 | 2.528 | 2.706 | 0.0008 | 0.018 | 0.00 | 0.019 | 0.019 |
| gs_izgara | 0.019 | 0.039 | 2.528 | 2.706 | 0.0008 | 0.018 | 0.00 | 0.019 | 0.019 |
- gürültü σ=0.005: pso_c|pso_b kazanç %-0.1 ± 0.0 GA [-0.1, -0.0] (+0/−9)
- gürültü σ=0.01: pso_c|pso_b kazanç %+0.0 ± 0.0 GA [-0.0, +0.0] (+5/−4)
- gürültü σ=0.02: pso_c|pso_b kazanç %-0.0 ± 0.0 GA [-0.0, +0.0] (+3/−6)
- bozucu ise: pso_c|pso_b %-0.1 ± 0.1 (+3/−6)
- bozucu tepe: pso_c|pso_b %-0.0 ± 0.1 (+4/−5)
- bozucu toparlanma: pso_c|pso_b %+nan ± nan (+0/−0)
- değişen ortam alt_ust: J pso_c|pso_b %-0.0 ± 0.0 (+0/−9)
- değişen ortam ust_alt: J pso_c|pso_b %+0.6 ± 0.4 (+9/−0)
- değişen ortam yarim_alt_ust: J pso_c|pso_b %+0.0 ± 0.0 (+9/−0)
- değişen ortam yarim_ust_alt: J pso_c|pso_b %+0.4 ± 0.2 (+9/−0)
- ortam ölçüm hatası pso_c: ±5%: ortalama artış %+0.1, en kötü işaret %+0.3, ebeveyne göre kazanç %-0.6; ±10%: ortalama artış %+0.2, en kötü işaret %+0.4, ebeveyne göre kazanç %-0.7
- ortam ölçüm hatası spsa_c: ±5%: ortalama artış %+0.0, en kötü işaret %+0.3, ebeveyne göre kazanç %+0.8; ±10%: ortalama artış %+0.0, en kötü işaret %+0.5, ebeveyne göre kazanç %+0.6
- ortam ölçüm hatası gs_egitim: ±5%: ortalama artış %+1.3, en kötü işaret %+1.6; ±10%: ortalama artış %+1.3, en kötü işaret %+1.6
- ortam ölçüm hatası gs_izgara: ±5%: ortalama artış %+1.3, en kötü işaret %+2.6; ±10%: ortalama artış %+1.3, en kötü işaret %+2.6
- gürültülü amaçla eğitim (temiz ölçüm): SPSA 0.951 (temiz eğitim 0.207); PSO 0.029 (temiz eğitim 0.019)

## E2 cstr

| kontrolcü | temiz | σ=0.005 | σ=0.01 | σ=0.02 | bozucu ISE | bozucu tepe | toparlanma | rampa J (alt→üst) | rampa J (üst→alt) |
|---|---|---|---|---|---|---|---|---|---|
| spsa_b | 1.197 | 1.349 | 5.788 | 8.209 | 0.0047 | 0.050 | 3.55 | 1000000.000 | 47.576 |
| spsa_c | 0.992 | 1.113 | 5.458 | 8.175 | 0.0048 | 0.050 | 3.76 | 1000000.000 | 47.597 |
| pso_b | 1.107 | 1.571 | 7.773 | 8.293 | 0.0032 | 0.038 | 3.28 | 1000000.000 | 47.491 |
| pso_c | 0.965 | 1.229 | 7.733 | 8.270 | 0.0032 | 0.038 | 3.42 | 1000000.000 | 47.506 |
| pso_b6 | 1.107 | 1.571 | 7.775 | 8.293 | 0.0032 | 0.038 | 3.29 | 1000000.000 | 47.491 |
| gs_egitim | 0.693 | 0.804 | 7.563 | 8.250 | 0.0036 | 0.041 | 3.72 | 1000000.000 | 47.533 |
| gs_izgara | 0.693 | 0.800 | 7.562 | 8.250 | 0.0036 | 0.041 | 3.72 | 1000000.000 | 47.525 |
- gürültü σ=0.005: pso_c|pso_b kazanç %+21.8 ± 11.4 GA [+14.8, +28.0] (+9/−0)
- gürültü σ=0.01: pso_c|pso_b kazanç %+0.5 ± 0.9 GA [+0.0, +1.1] (+7/−2)
- gürültü σ=0.02: pso_c|pso_b kazanç %+0.3 ± 0.2 GA [+0.2, +0.4] (+9/−0)
- bozucu ise: pso_c|pso_b %-0.9 ± 2.4 (+3/−6)
- bozucu tepe: pso_c|pso_b %+0.8 ± 1.2 (+8/−1)
- bozucu toparlanma: pso_c|pso_b %-4.2 ± 2.2 (+0/−9)
- değişen ortam alt_ust: J pso_c|pso_b %+0.0 ± 0.0 (+0/−0)
- değişen ortam ust_alt: J pso_c|pso_b %-0.0 ± 0.1 (+2/−7)
- değişen ortam yarim_alt_ust: J pso_c|pso_b %-0.1 ± 0.8 (+5/−4)
- değişen ortam yarim_ust_alt: J pso_c|pso_b %+0.1 ± 0.2 (+4/−5)
- ortam ölçüm hatası pso_c: ±5%: ortalama artış %+2.5, en kötü işaret %+8.3, ebeveyne göre kazanç %+5.9; ±10%: ortalama artış %+4.1, en kötü işaret %+13.7, ebeveyne göre kazanç %+1.2
- ortam ölçüm hatası spsa_c: ±5%: ortalama artış %+2.9, en kötü işaret %+13.2, ebeveyne göre kazanç %+6.9; ±10%: ortalama artış %+6.6, en kötü işaret %+24.2, ebeveyne göre kazanç %-1.7
- ortam ölçüm hatası gs_egitim: ±5%: ortalama artış %+7.3, en kötü işaret %+9.6; ±10%: ortalama artış %+18.4, en kötü işaret %+20.8
- ortam ölçüm hatası gs_izgara: ±5%: ortalama artış %+10.5, en kötü işaret %+22.5; ±10%: ortalama artış %+16.4, en kötü işaret %+24.2
- gürültülü amaçla eğitim (temiz ölçüm): SPSA 1.695 (temiz eğitim 1.197); PSO 1.411 (temiz eğitim 1.107)

## E3 dizel

| yapılandırma | ebeveyn | aşamalı | kazanç % (kendi maliyeti) | GA | kazanç % (varsayılan maliyet) | yeniden ayar | açık kapanma % |
|---|---|---|---|---|---|---|---|
| lam_0 | 1.295 | 0.934 | +27.8 ± 2.8 | [+26.1, +29.4] | +27.8 | 0.834 | 78.2 |
| lam_0.25 | 1.287 | 0.976 | +24.1 ± 5.2 | [+21.0, +27.1] | +24.1 | 0.833 | 68.5 |
| lam_0.75 | 1.436 | 1.237 | +13.8 ± 8.0 | [+8.9, +18.3] | +13.8 | 0.833 | 33.0 |
| lam_1 | 1.628 | 1.422 | +12.7 ± 9.4 | [+7.0, +17.9] | +12.7 | 0.858 | 26.7 |
| w_asim_dusuk | 1.286 | 1.165 | +9.4 ± 5.4 | [+6.0, +12.4] | +15.9 | 0.831 | 26.5 |
| w_ts_dusuk | 0.708 | 0.639 | +9.7 ± 0.3 | [+9.5, +9.8] | +16.1 | 0.537 | 40.0 |
| w_ts_yuksek | 3.445 | 3.095 | +10.4 ± 12.5 | [+3.2, +17.9] | +10.8 | 1.948 | 23.4 |
| w_ts_yok | 0.493 | 0.469 | +4.7 ± 0.1 | [+4.7, +4.8] | +21.5 | 0.460 | 71.3 |
| w_efor_yuksek | 2.765 | 2.536 | +8.3 ± 2.4 | [+6.9, +9.7] | +15.2 | 2.100 | 34.4 |
| w_yalniz_ise | 0.327 | 0.325 | +0.8 ± 0.0 | [+0.8, +0.8] | +9.0 | 0.320 | 35.2 |
| norm_esit | 1.564 | 1.464 | +6.4 ± 0.6 | [+6.1, +6.8] | +19.2 | 1.304 | 38.7 |
| norm_ayni_w | 0.698 | 0.583 | +16.5 ± 0.8 | [+16.0, +17.0] | +25.3 | 0.536 | 70.8 |

| λ | ebeveyn ort | ebeveyn en kötü koşul | aşamalı ort | aşamalı en kötü koşul |
|---|---|---|---|---|
| 0 | 1.295 | 1.894 | 0.934 | 1.370 |
| 0.25 | 1.287 | 1.888 | 0.976 | 1.368 |
| 0.5 | 1.313 | 1.855 | 1.077 | 1.398 |
| 0.75 | 1.436 | 1.782 | 1.237 | 1.553 |
| 1 | 1.628 | 1.760 | 1.422 | 1.628 |

| a × | c × | kazanç % ort ± std | en kötü tohum |
|---|---|---|---|
| 0.5 | 0.5 | +20.5 ± 3.1 | +14.4 |
| 0.5 | 1.0 | +18.1 ± 2.8 | +15.7 |
| 0.5 | 2.0 | +17.0 ± 3.8 | +13.9 |
| 1.0 | 0.5 | +17.9 ± 7.2 | +2.4 |
| 1.0 | 1.0 | +18.0 ± 4.9 | +9.8 |
| 1.0 | 2.0 | +15.7 ± 6.0 | +4.9 |
| 2.0 | 0.5 | +5.9 ± 8.4 | -0.4 |
| 2.0 | 1.0 | +10.3 ± 9.3 | -0.0 |
| 2.0 | 2.0 | +13.0 ± 7.9 | +0.0 |

## E3 isitici

| yapılandırma | ebeveyn | aşamalı | kazanç % (kendi maliyeti) | GA | kazanç % (varsayılan maliyet) | yeniden ayar | açık kapanma % |
|---|---|---|---|---|---|---|---|
| lam_0 | 11.548 | 11.157 | +3.4 ± 2.4 | [+1.9, +4.7] | +3.4 | 7.648 | 10.0 |
| lam_0.25 | 11.634 | 11.247 | +3.3 ± 1.3 | [+2.6, +4.1] | +3.3 | 7.890 | 10.3 |
| lam_0.75 | 11.894 | 11.626 | +2.3 ± 2.0 | [+1.1, +3.4] | +2.3 | 7.883 | 6.7 |
| lam_1 | 12.390 | 12.219 | +1.4 ± 1.2 | [+0.7, +2.1] | +1.4 | 7.646 | 3.6 |
| w_asim_dusuk | 11.315 | 10.684 | +5.5 ± 3.2 | [+3.7, +7.5] | +5.8 | 8.277 | 20.8 |
| w_ts_dusuk | 6.116 | 5.857 | +4.2 ± 0.5 | [+4.0, +4.6] | +1.8 | 4.888 | 21.1 |
| w_ts_yuksek | 33.785 | 30.230 | +10.5 ± 2.6 | [+8.8, +11.7] | +7.2 | 18.163 | 22.8 |
| w_ts_yok | 4.287 | 4.209 | +1.8 ± 0.0 | [+1.8, +1.8] | +13.4 | 4.121 | 47.4 |
| w_efor_yuksek | 20.589 | 19.797 | +3.8 ± 2.4 | [+2.3, +5.2] | +5.8 | 16.197 | 18.0 |
| w_yalniz_ise | 3.227 | 3.211 | +0.5 ± 0.0 | [+0.5, +0.5] | -1.8 | 3.165 | 26.9 |
| norm_esit | 2.207 | 2.121 | +3.9 ± 0.1 | [+3.9, +3.9] | +0.8 | 1.825 | 22.5 |
| norm_ayni_w | 1.459 | 1.321 | +10.8 ± 3.8 | [+8.4, +12.2] | +6.3 | 0.867 | 23.4 |

| λ | ebeveyn ort | ebeveyn en kötü koşul | aşamalı ort | aşamalı en kötü koşul |
|---|---|---|---|---|
| 0 | 11.548 | 14.033 | 11.157 | 13.180 |
| 0.25 | 11.634 | 13.481 | 11.247 | 12.924 |
| 0.5 | 11.899 | 13.198 | 11.580 | 12.812 |
| 0.75 | 11.894 | 13.118 | 11.626 | 12.697 |
| 1 | 12.390 | 13.129 | 12.219 | 12.704 |

| a × | c × | kazanç % ort ± std | en kötü tohum |
|---|---|---|---|
| 0.5 | 0.5 | +4.0 ± 2.8 | -0.6 |
| 0.5 | 1.0 | +3.3 ± 2.7 | -1.4 |
| 0.5 | 2.0 | +4.1 ± 2.4 | -0.4 |
| 1.0 | 0.5 | +3.9 ± 3.2 | -1.2 |
| 1.0 | 1.0 | +2.6 ± 3.1 | -2.3 |
| 1.0 | 2.0 | +4.1 ± 2.5 | +0.0 |
| 2.0 | 0.5 | +4.2 ± 2.7 | +0.0 |
| 2.0 | 1.0 | +3.5 ± 3.3 | -1.9 |
| 2.0 | 2.0 | +4.3 ± 2.2 | +0.6 |

## E3 motor

| yapılandırma | ebeveyn | aşamalı | kazanç % (kendi maliyeti) | GA | kazanç % (varsayılan maliyet) | yeniden ayar | açık kapanma % |
|---|---|---|---|---|---|---|---|
| lam_0 | 0.019 | 0.019 | +0.2 ± 0.1 | [+0.1, +0.2] | +0.2 | 0.019 | 56.2 |
| lam_0.25 | 0.019 | 0.019 | +0.1 ± 0.1 | [+0.0, +0.1] | +0.1 | 0.019 | 19.9 |
| lam_0.75 | 0.019 | 0.019 | +0.1 ± 0.1 | [+0.0, +0.1] | +0.1 | 0.019 | 10.5 |
| lam_1 | 0.019 | 0.019 | +0.0 ± 0.0 | [+0.0, +0.0] | +0.0 | 0.019 | 0.0 |
| w_asim_dusuk | 0.028 | 0.028 | +0.0 ± 0.0 | [+0.0, +0.0] | -0.0 | 0.018 | 0.1 |
| w_ts_dusuk | 0.011 | 0.011 | +0.0 ± 0.0 | [+0.0, +0.0] | +0.0 | 0.011 | 0.0 |
| w_ts_yuksek | 0.048 | 0.048 | -0.0 ± 0.0 | [-0.0, +0.0] | -0.0 | 0.047 | -0.5 |
| w_ts_yok | 0.009 | 0.009 | +0.0 ± 0.0 | [-0.0, +0.0] | -0.5 | 0.009 | 0.2 |
| w_efor_yuksek | 0.024 | 0.024 | +0.1 ± 0.1 | [+0.0, +0.1] | +0.0 | 0.024 | 5.3 |
| w_yalniz_ise | 0.008 | 0.008 | +0.0 ± 0.0 | [+0.0, +0.0] | -0.1 | 0.008 | 41.6 |
| norm_esit | 1.496 | 1.496 | +0.0 ± 0.0 | [+0.0, +0.0] | +0.0 | 1.495 | 3.8 |
| norm_ayni_w | 0.212 | 0.212 | +0.0 ± 0.0 | [+0.0, +0.0] | +0.0 | 0.211 | 0.0 |

| λ | ebeveyn ort | ebeveyn en kötü koşul | aşamalı ort | aşamalı en kötü koşul |
|---|---|---|---|---|
| 0 | 0.019 | 0.019 | 0.019 | 0.019 |
| 0.25 | 0.019 | 0.019 | 0.019 | 0.019 |
| 0.7 | 0.019 | 0.019 | 0.019 | 0.019 |
| 0.75 | 0.019 | 0.019 | 0.019 | 0.019 |
| 1 | 0.019 | 0.019 | 0.019 | 0.019 |

| a × | c × | kazanç % ort ± std | en kötü tohum |
|---|---|---|---|
| 0.5 | 0.5 | +0.1 ± 0.2 | -0.4 |
| 0.5 | 1.0 | -0.2 ± 0.2 | -0.4 |
| 0.5 | 2.0 | -0.3 ± 0.2 | -0.4 |
| 1.0 | 0.5 | +0.2 ± 0.0 | +0.1 |
| 1.0 | 1.0 | -0.2 ± 0.2 | -0.4 |
| 1.0 | 2.0 | -0.1 ± 0.2 | -0.4 |
| 2.0 | 0.5 | -0.0 ± 0.3 | -0.4 |
| 2.0 | 1.0 | -0.1 ± 0.2 | -0.4 |
| 2.0 | 2.0 | -0.0 ± 0.1 | -0.3 |

## E3 cstr

| yapılandırma | ebeveyn | aşamalı | kazanç % (kendi maliyeti) | GA | kazanç % (varsayılan maliyet) | yeniden ayar | açık kapanma % |
|---|---|---|---|---|---|---|---|
| lam_0 | 1.072 | 0.785 | +26.8 ± 4.4 | [+24.3, +29.4] | +26.8 | 0.693 | 75.6 |
| lam_0.25 | 1.086 | 0.893 | +17.9 ± 9.3 | [+12.2, +23.1] | +17.9 | 0.693 | 49.1 |
| lam_0.75 | 1.117 | 1.011 | +9.6 ± 4.1 | [+6.9, +11.7] | +9.6 | 0.693 | 25.2 |
| lam_1 | 1.118 | 1.035 | +7.4 ± 4.4 | [+4.7, +9.8] | +7.4 | 0.693 | 19.3 |
| w_asim_dusuk | 1.095 | 1.012 | +7.6 ± 6.5 | [+3.8, +11.4] | +8.3 | 0.693 | 20.5 |
| w_ts_dusuk | 0.528 | 0.492 | +6.7 ± 0.6 | [+6.4, +7.1] | +14.3 | 0.439 | 39.9 |
| w_ts_yuksek | 3.394 | 2.969 | +13.0 ± 12.1 | [+5.8, +19.9] | +9.8 | 1.645 | 24.3 |
| w_ts_yok | 0.379 | 0.376 | +0.6 ± 0.1 | [+0.6, +0.7] | +26.8 | 0.373 | 42.8 |
| w_efor_yuksek | 1.451 | 1.289 | +11.2 ± 6.9 | [+7.1, +15.1] | +15.1 | 1.059 | 41.3 |
| w_yalniz_ise | 0.333 | 0.333 | +0.1 ± 0.0 | [+0.1, +0.1] | +0.9 | 0.332 | 16.7 |
| norm_esit | 2.130 | 2.022 | +5.1 ± 0.7 | [+4.6, +5.5] | +18.2 | 1.880 | 43.2 |
| norm_ayni_w | 0.932 | 0.831 | +10.9 ± 0.7 | [+10.5, +11.3] | +26.2 | 0.775 | 64.3 |

| λ | ebeveyn ort | ebeveyn en kötü koşul | aşamalı ort | aşamalı en kötü koşul |
|---|---|---|---|---|
| 0 | 1.072 | 1.456 | 0.785 | 0.932 |
| 0.25 | 1.086 | 1.405 | 0.893 | 1.048 |
| 0.5 | 1.107 | 1.354 | 0.965 | 1.073 |
| 0.75 | 1.117 | 1.343 | 1.011 | 1.085 |
| 1 | 1.118 | 1.344 | 1.035 | 1.136 |

| a × | c × | kazanç % ort ± std | en kötü tohum |
|---|---|---|---|
| 0.5 | 0.5 | +14.3 ± 5.5 | +0.0 |
| 0.5 | 1.0 | +15.1 ± 2.4 | +10.8 |
| 0.5 | 2.0 | +13.2 ± 1.3 | +10.8 |
| 1.0 | 0.5 | +9.8 ± 7.4 | +0.0 |
| 1.0 | 1.0 | +12.9 ± 5.3 | +0.0 |
| 1.0 | 2.0 | +14.5 ± 4.4 | +7.2 |
| 2.0 | 0.5 | +14.9 ± 3.4 | +8.4 |
| 2.0 | 1.0 | +12.7 ± 5.1 | +0.0 |
| 2.0 | 2.0 | +14.7 ± 3.5 | +9.6 |

## E4 dizel  (zarf taraması Sobol-2048, eşik 1.15)

| varyant | eğitim kazancı % | zarf kazancı % | en kötü oran ort / medyan / maks | oran>eşik payı % ort | geri tepen tohum | yeni güvensiz nokta |
|---|---|---|---|---|---|---|
| lin_8_spsa3000 | +18.0 ± 4.9 | +13.9 ± 6.6 | 1.96 / 1.59 / 5.20 | 5.1 | 10/10 | 0.1 |
| lin_16_spsa3000 | +12.2 ± 6.7 | +12.0 ± 6.9 | 1.59 / 1.62 / 2.07 | 3.9 | 8/10 | 0.0 |
| lin_64_spsa3000 | +13.9 ± 3.6 | +21.1 ± 4.2 | 1.48 / 1.43 / 1.72 | 0.6 | 9/10 | 0.0 |
| us_8_spsa3000 | +16.8 ± 1.3 | +18.1 ± 3.5 | 1.57 / 1.55 / 1.66 | 0.7 | 10/10 | 0.0 |
| us_16_spsa3000 | +16.8 ± 0.6 | +20.5 ± 2.2 | 1.24 / 1.20 / 1.55 | 0.6 | 5/10 | 0.0 |
| us_64_spsa3000 | +13.2 ± 2.7 | +21.5 ± 2.2 | 1.56 / 1.56 / 1.63 | 1.2 | 10/10 | 0.0 |
| tanh_8_spsa3000 | +21.6 ± 3.4 | +5.8 ± 12.4 | 2.36 / 2.06 / 3.63 | 17.9 | 10/10 | 0.0 |
| tanh_16_spsa3000 | +14.4 ± 9.2 | +6.4 ± 8.4 | 2.29 / 2.19 / 4.31 | 14.9 | 9/10 | 0.0 |
| tanh_64_spsa3000 | +16.5 ± 5.0 | +23.5 ± 3.9 | 1.79 / 1.80 / 2.21 | 1.8 | 10/10 | 0.0 |
| kare_8_spsa3000 | +10.5 ± 11.8 | +4.3 ± 9.9 | 1.60 / 1.21 / 3.43 | 7.4 | 5/10 | 0.0 |
| kare_16_spsa3000 | +13.3 ± 6.6 | -2.2 ± 23.2 | 2.44 / 1.74 / 4.84 | 17.2 | 9/10 | 5.9 |
| kare_64_spsa3000 | +4.9 ± 7.3 | +19.0 ± 4.5 | 1.74 / 1.65 / 3.03 | 1.9 | 8/10 | 0.0 |
| lin_8_spsa9000 | +19.2 ± 4.7 | +13.7 ± 4.4 | 1.79 / 1.59 / 3.19 | 5.4 | 10/10 | 0.0 |
| lin_8_pso3000 | +27.7 ± 2.3 | +14.1 ± 3.9 | 1.72 / 1.62 / 2.02 | 10.6 | 10/10 | 0.0 |
| lin_8_pso9000 | +28.5 ± 2.1 | +13.5 ± 3.6 | 1.74 / 1.71 / 2.02 | 11.5 | 10/10 | 0.0 |
| lin_64_pso9000 | +12.8 ± 2.6 | +26.1 ± 1.8 | 1.59 / 1.59 / 1.73 | 0.8 | 10/10 | 0.0 |
| kare_8_spsa9000 | +14.6 ± 12.8 | +6.6 ± 8.3 | 1.46 / 1.38 / 2.22 | 6.6 | 6/10 | 0.0 |
| kare_8_pso3000 | +27.5 ± 1.6 | +9.7 ± 9.5 | 2.18 / 1.82 / 4.43 | 12.9 | 10/10 | 1.8 |
| kare_8_pso9000 | +29.1 ± 1.5 | +7.5 ± 11.2 | 2.34 / 2.00 / 4.59 | 16.0 | 10/10 | 4.3 |
| kare_64_pso9000 | +13.2 ± 6.8 | +25.9 ± 2.3 | 1.18 / 1.07 / 1.50 | 0.2 | 4/10 | 0.0 |
| lin_8_spsa3000_genis | +18.8 ± 4.7 | +10.4 ± 12.3 | 2.08 / 1.60 / 5.13 | 6.9 | 10/10 | 4.3 |
| lin_8_pso9000_genis | +28.7 ± 2.5 | +14.1 ± 4.1 | 2.06 / 1.69 / 4.68 | 8.6 | 10/10 | 0.5 |
| lin_8_spsa3000_lam0 | +23.7 ± 3.7 | +16.1 ± 4.5 | 1.57 / 1.54 / 1.71 | 5.1 | 10/10 | 0.0 |
| lin_8_spsa3000_lam1 | +5.6 ± 8.2 | +2.1 ± 9.4 | 1.97 / 1.64 / 5.12 | 13.0 | 8/10 | 0.2 |

## E4 isitici  (zarf taraması Sobol-2048, eşik 1.15)

| varyant | eğitim kazancı % | zarf kazancı % | en kötü oran ort / medyan / maks | oran>eşik payı % ort | geri tepen tohum | yeni güvensiz nokta |
|---|---|---|---|---|---|---|
| lin_8_spsa3000 | +2.6 ± 3.1 | +0.7 ± 2.4 | 1.23 / 1.29 / 1.35 | 10.6 | 8/10 | 0.0 |
| lin_16_spsa3000 | +3.9 ± 3.3 | +2.1 ± 2.1 | 1.19 / 1.20 / 1.28 | 7.5 | 9/10 | 0.0 |
| lin_64_spsa3000 | +2.4 ± 1.8 | +2.4 ± 2.2 | 1.17 / 1.17 / 1.29 | 4.9 | 8/10 | 0.0 |
| us_8_spsa3000 | +1.3 ± 1.1 | +0.2 ± 1.1 | 1.14 / 1.08 / 1.31 | 1.9 | 4/10 | 0.0 |
| tanh_8_spsa3000 | +3.5 ± 3.0 | +1.3 ± 2.3 | 1.18 / 1.19 / 1.32 | 7.3 | 6/10 | 0.0 |
| kare_8_spsa3000 | +5.2 ± 5.1 | +2.7 ± 2.7 | 1.14 / 1.16 / 1.28 | 5.1 | 6/10 | 0.0 |
| lin_8_spsa9000 | +4.3 ± 2.4 | +2.2 ± 1.7 | 1.18 / 1.20 / 1.30 | 7.0 | 8/10 | 0.0 |
| lin_8_pso3000 | +5.6 ± 2.0 | +2.7 ± 1.4 | 1.15 / 1.17 / 1.19 | 3.0 | 8/10 | 0.0 |
| lin_8_pso9000 | +5.6 ± 2.0 | +2.7 ± 1.4 | 1.17 / 1.17 / 1.19 | 3.0 | 8/10 | 0.0 |
| lin_64_pso9000 | +0.2 ± 1.1 | +2.9 ± 1.6 | 1.16 / 1.17 / 1.18 | 3.0 | 9/10 | 0.0 |
| kare_8_spsa9000 | +5.3 ± 5.0 | +2.4 ± 3.2 | 1.18 / 1.17 / 1.40 | 5.8 | 7/10 | 0.0 |
| kare_8_pso3000 | +5.1 ± 3.4 | +3.0 ± 2.3 | 1.15 / 1.17 / 1.24 | 6.1 | 6/10 | 0.0 |
| kare_8_pso9000 | +5.5 ± 3.5 | +3.2 ± 2.2 | 1.17 / 1.19 / 1.25 | 4.8 | 8/10 | 0.0 |
| lin_8_spsa3000_genis | +3.0 ± 2.7 | +0.9 ± 2.2 | 1.21 / 1.25 / 1.31 | 9.2 | 7/10 | 0.0 |
| lin_8_pso9000_genis | +5.6 ± 1.9 | +2.7 ± 1.3 | 1.16 / 1.17 / 1.19 | 3.3 | 7/10 | 0.0 |
| lin_8_spsa3000_lam0 | +3.2 ± 2.8 | +1.2 ± 1.1 | 1.06 / 1.06 / 1.18 | 0.4 | 1/10 | 0.0 |
| lin_8_spsa3000_lam1 | -1.0 ± 2.9 | -1.4 ± 2.6 | 1.28 / 1.32 / 1.36 | 15.0 | 9/10 | 0.0 |

## E4 cstr  (zarf taraması Sobol-2048, eşik 1.15)

| varyant | eğitim kazancı % | zarf kazancı % | en kötü oran ort / medyan / maks | oran>eşik payı % ort | geri tepen tohum | yeni güvensiz nokta |
|---|---|---|---|---|---|---|
| lin_8_spsa3000 | +12.9 ± 5.3 | +2.9 ± 2.3 | 1.49 / 1.41 / 2.55 | 10.1 | 9/10 | 0.0 |
| lin_16_spsa3000 | +10.4 ± 4.2 | +2.3 ± 3.4 | 1.65 / 1.20 / 5.14 | 9.1 | 8/10 | 0.0 |
| lin_64_spsa3000 | +10.9 ± 1.0 | +4.5 ± 0.9 | 1.19 / 1.15 / 1.36 | 1.7 | 4/10 | 0.0 |
| us_8_spsa3000 | +7.2 ± 1.9 | +3.0 ± 0.8 | 1.18 / 1.16 / 1.23 | 0.8 | 7/10 | 0.0 |
| tanh_8_spsa3000 | +10.1 ± 8.2 | -11.9 ± 13.9 | 4.02 / 3.64 / 8.00 | 35.3 | 10/10 | 0.0 |
| kare_8_spsa3000 | +10.1 ± 9.2 | +0.8 ± 9.0 | 1.81 / 1.50 / 3.92 | 12.1 | 8/10 | 0.0 |
| lin_8_spsa9000 | +13.3 ± 5.5 | +3.1 ± 2.4 | 1.51 / 1.42 / 2.55 | 10.3 | 9/10 | 0.0 |
| lin_8_pso3000 | +17.0 ± 2.4 | +2.5 ± 2.2 | 1.69 / 1.58 / 2.78 | 14.4 | 10/10 | 0.0 |
| lin_8_pso9000 | +17.5 ± 2.3 | +2.8 ± 1.3 | 1.60 / 1.53 / 2.26 | 12.9 | 10/10 | 0.0 |
| lin_64_pso9000 | +11.2 ± 2.6 | +6.1 ± 1.3 | 1.31 / 1.37 / 1.39 | 1.1 | 9/10 | 0.0 |
| kare_8_spsa9000 | +12.4 ± 10.1 | +3.2 ± 5.5 | 1.53 / 1.36 / 2.52 | 8.9 | 8/10 | 0.0 |
| kare_8_pso3000 | +24.8 ± 2.7 | +8.1 ± 3.8 | 2.14 / 1.59 / 6.60 | 9.7 | 10/10 | 0.0 |
| kare_8_pso9000 | +27.4 ± 1.8 | +9.6 ± 2.1 | 1.64 / 1.45 / 2.50 | 8.5 | 10/10 | 0.0 |
| lin_8_spsa3000_genis | +14.6 ± 2.1 | -0.2 ± 13.6 | 2.22 / 1.41 / 9.24 | 13.3 | 10/10 | 5.3 |
| lin_8_pso9000_genis | +17.9 ± 2.6 | +2.2 ± 5.2 | 2.17 / 1.49 / 8.91 | 10.6 | 10/10 | 0.7 |
| lin_8_spsa3000_lam0 | +16.7 ± 1.8 | +4.8 ± 0.5 | 1.65 / 1.49 / 2.41 | 15.5 | 10/10 | 0.0 |
| lin_8_spsa3000_lam1 | +8.4 ± 6.0 | +2.4 ± 1.8 | 1.31 / 1.38 / 1.70 | 5.6 | 7/10 | 0.0 |

## E5 dizel  (B=2048, 5 tekrar, 10 kontrolcü)

Başvuru en kötü oran (tohum bazında): [5.204, 1.69, 1.616, 1.545, 1.964, 1.609, 1.562, 1.424, 1.609, 1.605]

| arayıcı | bulunan / başvuru ort | min | %95'e ulaşan koşu payı | ilk ulaşma medyan | 512'de | 1024'te | kenar sayısı ort |
|---|---|---|---|---|---|---|---|
| sobol | 0.970 ± 0.019 | 0.927 | 84% | 878.5 | 0.913 | 0.944 | 104 |
| rastgele | 0.974 ± 0.029 | 0.887 | 84% | 556.0 | 0.907 | 0.959 | 101 |
| de | 1.010 ± 0.069 | 0.678 | 94% | 83.0 | 1.005 | 1.009 | 1773 |
| sac | 0.984 ± 0.061 | 0.706 | 88% | 235.0 | 0.960 | 0.979 | 1559 |
- SAC − sobol (bulunan/başvuru, kontrolcü ortalaması): +0.0146 GA [-0.0105, +0.0349]; SAC iyi 7, kötü 3; p=0.19
- SAC − rastgele (bulunan/başvuru, kontrolcü ortalaması): +0.0100 GA [-0.0199, +0.0362]; SAC iyi 7, kötü 3; p=0.43
- SAC − de (bulunan/başvuru, kontrolcü ortalaması): -0.0253 GA [-0.0629, +0.0096]; SAC iyi 2, kötü 8; p=0.16
- Başvuru en kötü ortam (tohum bazında): [-19.76, 82.88, 45.9]; [41.59, 101.19, 45.9]; [28.92, 100.78, 45.7]; [31.23, 100.93, 40.44]; [41.59, 101.19, 45.9]; [30.33, 101.27, 44.99]; [23.71, 101.15, 35.12]; [30.33, 101.27, 44.99]; [14.43, 101.2, 36.79]; [31.99, 100.83, 45.99]

## E5 dizel_g  (B=2048, 5 tekrar, 10 kontrolcü)

Başvuru en kötü oran (tohum bazında): [1.471, 1.071, 1.851, 4.067, 1.834, 2.41, 1.828, 1.862, 1.591, 1.663]

| arayıcı | bulunan / başvuru ort | min | %95'e ulaşan koşu payı | ilk ulaşma medyan | 512'de | 1024'te | kenar sayısı ort |
|---|---|---|---|---|---|---|---|
| sobol | 0.965 ± 0.053 | 0.697 | 78% | 674.0 | 0.891 | 0.945 | 195 |
| rastgele | 0.961 ± 0.074 | 0.616 | 80% | 485.5 | 0.862 | 0.935 | 197 |
| de | 1.005 ± 0.101 | 0.342 | 94% | 81.0 | 1.000 | 1.004 | 1621 |
| sac | 0.985 ± 0.069 | 0.722 | 82% | 156.0 | 0.984 | 0.985 | 1601 |
- SAC − sobol (bulunan/başvuru, kontrolcü ortalaması): +0.0202 GA [-0.0111, +0.0516]; SAC iyi 5, kötü 5; p=0.38
- SAC − rastgele (bulunan/başvuru, kontrolcü ortalaması): +0.0240 GA [-0.0154, +0.0660]; SAC iyi 5, kötü 5; p=0.56
- SAC − de (bulunan/başvuru, kontrolcü ortalaması): -0.0195 GA [-0.0560, +0.0227]; SAC iyi 2, kötü 8; p=0.11
- Başvuru en kötü ortam (tohum bazında): [30.33, 101.27, 44.99]; [-18.97, 70.07, 41.62]; [-19.43, 73.18, 45.76]; [-18.63, 70.95, 45.99]; [31.99, 100.83, 45.99]; [-18.63, 70.95, 45.99]; [10.79, 99.29, 35.29]; [-18.61, 74.52, 45.72]; [-19.76, 82.88, 45.9]; [30.33, 101.27, 44.99]

## E5 cstr  (B=2048, 5 tekrar, 10 kontrolcü)

Başvuru en kötü oran (tohum bazında): [1.466, 1.686, 1.0, 1.638, 1.355, 1.381, 1.559, 3.056, 1.419, 1.43]

| arayıcı | bulunan / başvuru ort | min | %95'e ulaşan koşu payı | ilk ulaşma medyan | 512'de | 1024'te | kenar sayısı ort |
|---|---|---|---|---|---|---|---|
| sobol | 0.951 ± 0.068 | 0.752 | 62% | 36.0 | 0.923 | 0.942 | 207 |
| rastgele | 0.937 ± 0.076 | 0.739 | 60% | 48.0 | 0.909 | 0.929 | 204 |
| de | 1.026 ± 0.050 | 0.991 | 100% | 71.5 | 1.026 | 1.026 | 1711 |
| sac | 1.010 ± 0.028 | 0.980 | 100% | 157.0 | 1.008 | 1.010 | 1633 |
- SAC − sobol (bulunan/başvuru, kontrolcü ortalaması): +0.0583 GA [+0.0209, +0.1003]; SAC iyi 8, kötü 1; p=0.027
- SAC − rastgele (bulunan/başvuru, kontrolcü ortalaması): +0.0723 GA [+0.0259, +0.1248]; SAC iyi 8, kötü 1; p=0.012
- SAC − de (bulunan/başvuru, kontrolcü ortalaması): -0.0166 GA [-0.0336, -0.0039]; SAC iyi 0, kötü 9; p=0.0039
- Başvuru en kötü ortam (tohum bazında): [118.89, 1.03, 359.25]; [119.88, 1.09, 359.74]; [90.72, 1.04, 353.55]; [81.28, 0.9, 359.45]; [80.78, 0.91, 359.98]; [80.09, 0.9, 341.01]; [119.28, 1.02, 359.89]; [80.47, 0.91, 340.23]; [119.28, 1.02, 359.89]; [119.28, 1.02, 359.89]

## E6 dizel

| protokol | aşama | deney | güvensiz ort (min–maks) | pay % | K1 | K2 | K3 | son J ort |
|---|---|---|---|---|---|---|---|---|
| gonderilen | asama1_spsa | 24000 | 16346 (7878–23972) | 68.1 | 0 | 14857 | 1490 | 5.862 |
| gonderilen | asama1_pso | 24000 | 3823 (851–21100) | 15.9 | 17 | 3738 | 68 | 1.824 |
| gonderilen | asama2 | 24000 | 2104 (0–21004) | 8.8 | 0 | 2104 | 0 | 1.572 |
| izlemeli | asama1_spsa | 22863 | 156 (14–1004) | 0.9 | 0 | 156 | 0 | 3.980 |
| izlemeli | asama1_pso | 24000 | 1217 (769–1715) | 5.1 | 57 | 1111 | 49 | 1.313 |
| izlemeli | asama2 | 24008 | 0 (0–1) | 0.0 | 0 | 0 | 0 | 1.077 |
| gonderilen | asama2_spsa_ebeveyn | 24000 | 14705 (6000–23265) | 61.3 | 0 | 14230 | 474 | 5.009 |
| izlemeli | asama2_spsa_ebeveyn | 23778 | 31 (2–283) | 0.1 | 0 | 31 | 0 | 2.015 |

## E6 isitici

| protokol | aşama | deney | güvensiz ort (min–maks) | pay % | K1 | K2 | K3 | son J ort |
|---|---|---|---|---|---|---|---|---|
| gonderilen | asama1_spsa | 18000 | 757 (82–3008) | 4.2 | 26 | 732 | 0 | 14.342 |
| gonderilen | asama1_pso | 18000 | 1030 (861–1098) | 5.7 | 261 | 764 | 6 | 11.804 |
| gonderilen | asama2 | 18000 | 3 (0–18) | 0.0 | 0 | 3 | 0 | 11.370 |
| izlemeli | asama1_spsa | 16801 | 204 (2–998) | 1.7 | 201 | 4 | 0 | 15.428 |
| izlemeli | asama1_pso | 18000 | 1535 (1107–2402) | 8.5 | 527 | 1000 | 8 | 11.899 |
| izlemeli | asama2 | 18006 | 1 (0–1) | 0.0 | 0 | 1 | 0 | 11.580 |
| gonderilen | asama2_spsa_ebeveyn | 18000 | 2 (0–11) | 0.0 | 0 | 2 | 0 | 12.400 |
| izlemeli | asama2_spsa_ebeveyn | 18004 | 1 (0–3) | 0.0 | 0 | 1 | 0 | 13.351 |

## E6 motor

| protokol | aşama | deney | güvensiz ort (min–maks) | pay % | K1 | K2 | K3 | son J ort |
|---|---|---|---|---|---|---|---|---|
| gonderilen | asama1_spsa | 15000 | 6441 (130–14960) | 42.9 | 9 | 27 | 6405 | 0.149 |
| gonderilen | asama1_pso | 15000 | 409 (340–538) | 2.7 | 12 | 48 | 349 | 0.019 |
| gonderilen | asama2 | 15000 | 0 (0–0) | 0.0 | 0 | 0 | 0 | 0.019 |
| izlemeli | asama1_spsa | 12863 | 1745 (5–4620) | 16.6 | 93 | 1649 | 2 | 0.207 |
| izlemeli | asama1_pso | 15000 | 945 (660–1159) | 6.3 | 16 | 58 | 871 | 0.019 |
| izlemeli | asama2 | 15005 | 0 (0–0) | 0.0 | 0 | 0 | 0 | 0.019 |
| gonderilen | asama2_spsa_ebeveyn | 15000 | 1500 (0–15000) | 10.0 | 0 | 0 | 1500 | 0.148 |
| izlemeli | asama2_spsa_ebeveyn | 15005 | 0 (0–0) | 0.0 | 0 | 0 | 0 | 0.206 |

## E6 cstr

| protokol | aşama | deney | güvensiz ort (min–maks) | pay % | K1 | K2 | K3 | son J ort |
|---|---|---|---|---|---|---|---|---|
| gonderilen | asama1_spsa | 24000 | 198 (0–1020) | 0.8 | 0 | 198 | 0 | 1.183 |
| gonderilen | asama1_pso | 24000 | 1367 (1109–1538) | 5.7 | 402 | 966 | 0 | 1.109 |
| gonderilen | asama2 | 24000 | 466 (65–3546) | 1.9 | 0 | 466 | 0 | 1.071 |
| izlemeli | asama1_spsa | 24004 | 6 (0–11) | 0.0 | 1 | 5 | 0 | 1.197 |
| izlemeli | asama1_pso | 24000 | 6363 (4687–7748) | 26.5 | 1622 | 4740 | 0 | 1.107 |
| izlemeli | asama2 | 24006 | 2 (0–5) | 0.0 | 0 | 2 | 0 | 0.965 |
| gonderilen | asama2_spsa_ebeveyn | 24000 | 239 (0–1499) | 1.0 | 0 | 239 | 0 | 0.939 |
| izlemeli | asama2_spsa_ebeveyn | 24008 | 0 (0–1) | 0.0 | 0 | 0 | 0 | 0.992 |

## E7 dizel

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 0/10 | 0.9905 | 0 | 0/10 | 49.0 | 1.74 | 0.204 |
| pso_c | 0/10 | 0.9955 | 0 | 0/10 | 52.1 | 1.95 | 0.180 |
| spsa_b | 1/10 | 1.0011 | 0 | 0/10 | 34.0 | 1.11 | 0.110 |
| spsa_c | 0/10 | 0.9964 | 6 | 1/10 | 55.4 | 1.08 | 0.184 |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3672, kararlı 328. Gönderilen ölçüt (|y|>10) kararsızların 0 tanesini yakaladı. İzleme kuralları: kararsızların 3559 tanesi yakalandı, 113 kaçtı; kararlıların 8 tanesi reddedildi.

## E7 dizel_g

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 1/10 | 1.1513 | 1024 | 1/10 | 49.3 | 1.75 | 0.204 |
| pso_c | 1/10 | 1.1511 | 1015 | 1/10 | 54.7 | 1.77 | 0.204 |
| spsa_b | 10/10 | 1.1691 | 6362 | 10/10 | — | — | — |
| spsa_c | 10/10 | 1.2059 | 5979 | 10/10 | — | — | — |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3672, kararlı 328. Gönderilen ölçüt (|y|>10) kararsızların 0 tanesini yakaladı. İzleme kuralları: kararsızların 3559 tanesi yakalandı, 113 kaçtı; kararlıların 8 tanesi reddedildi.

## E7 isitici

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 0/10 | 0.9989 | 0 | 0/10 | 20.4 | 1.35 | 0.312 |
| pso_c | 0/10 | 0.9992 | 0 | 0/10 | 29.7 | 1.88 | 0.672 |
| spsa_b | 0/10 | 0.9996 | 0 | 0/10 | 4.5 | 1.08 | 0.062 |
| spsa_c | 0/10 | 0.9992 | 0 | 0/10 | 18.9 | 1.24 | 0.267 |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3500, kararlı 500. Gönderilen ölçüt (|y|>10) kararsızların 0 tanesini yakaladı. İzleme kuralları: kararsızların 3451 tanesi yakalandı, 49 kaçtı; kararlıların 147 tanesi reddedildi.

## E7 isitici_g

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 0/10 | 0.9989 | 0 | 0/10 | 22.4 | 1.53 | 0.401 |
| pso_c | 0/10 | 0.9992 | 0 | 0/10 | 38.1 | 2.45 | 1.051 |
| spsa_b | 0/10 | 0.9995 | 0 | 0/10 | 8.0 | 1.09 | 0.095 |
| spsa_c | 0/10 | 0.9996 | 0 | 0/10 | 31.5 | 1.93 | 0.688 |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3500, kararlı 500. Gönderilen ölçüt (|y|>10) kararsızların 0 tanesini yakaladı. İzleme kuralları: kararsızların 3451 tanesi yakalandı, 49 kaçtı; kararlıların 147 tanesi reddedildi.

## E7 motor

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 0/10 | 1.0000 | 0 | 0/10 | 67.8 | — | 0.003 |
| pso_c | 0/10 | 1.0000 | 0 | 0/10 | 67.8 | — | 0.003 |
| spsa_b | 0/10 | 0.9984 | 0 | 0/10 | 67.4 | — | 0.004 |
| spsa_c | 0/10 | 0.9985 | 0 | 0/10 | 66.8 | — | 0.004 |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3214, kararlı 786. Gönderilen ölçüt (|y|>10) kararsızların 1 tanesini yakaladı. İzleme kuralları: kararsızların 3208 tanesi yakalandı, 6 kaçtı; kararlıların 16 tanesi reddedildi.

## E7 motor_g

| kontrolcü | eğitimde ρ≥1 olan tohum | en büyük ρ (eğitim) | zarfta kararsız nokta (toplam / 10×1024) | kararsız noktası olan tohum | en küçük faz payı ° | en küçük kazanç payı | en küçük gecikme payı |
|---|---|---|---|---|---|---|---|
| pso_b | 0/10 | 1.0000 | 0 | 0/10 | 67.8 | — | 0.003 |
| pso_c | 0/10 | 1.0000 | 0 | 0/10 | 67.8 | — | 0.003 |
| spsa_b | 1/10 | 1.8863 | 1024 | 1/10 | 69.9 | — | 0.004 |
| spsa_c | 1/10 | 2.0376 | 1024 | 1/10 | 69.3 | — | 0.004 |

Rastgele 4000 kazanç kümesi: doğrusal kararsız 3214, kararlı 786. Gönderilen ölçüt (|y|>10) kararsızların 1 tanesini yakaladı. İzleme kuralları: kararsızların 3208 tanesi yakalandı, 6 kaçtı; kararlıların 16 tanesi reddedildi.

## E8 dizel

| yöntem | eğitim ort ± std | ebeveyne göre % | aşamalıya göre % | açık kapanma % (ort.) | zarf ort | zarfta ebeveyne göre % (+/−) | zarf açık kapanma % | zarfta en kötü oran ort/maks | zarfta oran>1.15 payı % | zarfta güvensiz |
|---|---|---|---|---|---|---|---|---|---|---|
| ortak_pso6 | 1.242 ± 0.290 | +5.1 | -16.6 | 15 | 1.632 | -26.2 (2/8) | -75 | 3.13/6.33 | 48.5 | 8 | eğitimde güvensiz deney ort 952 (%2.0) |
| ince | 0.901 ± 0.020 | +31.3 | +16.0 | 86 | 1.099 | +15.2 (9/1) | 41 | 1.74/5.34 | 5.4 | 3 | eğitimde güvensiz deney ort 759 (%3.2) |
| ince_spsa | 1.023 ± 0.065 | +22.1 | +4.8 | 60 | 1.171 | +9.5 (8/2) | 28 | 1.83/3.22 | 11.1 | 0 | eğitimde güvensiz deney ort 10 (%0.0) |

## E8 isitici

| yöntem | eğitim ort ± std | ebeveyne göre % | aşamalıya göre % | açık kapanma % (ort.) | zarf ort | zarfta ebeveyne göre % (+/−) | zarf açık kapanma % | zarfta en kötü oran ort/maks | zarfta oran>1.15 payı % | zarfta güvensiz |
|---|---|---|---|---|---|---|---|---|---|---|
| ortak_pso6 | 8.775 ± 0.283 | +26.2 | +24.1 | 74 | 8.910 | +24.9 (10/0) | 70 | 1.00/1.12 | 0.0 | 0 | eğitimde güvensiz deney ort 1235 (%3.4) |
| ince | 9.097 ± 0.563 | +23.5 | +21.4 | 66 | 8.932 | +24.7 (10/0) | 69 | 0.99/1.13 | 0.0 | 0 | eğitimde güvensiz deney ort 1045 (%5.8) |
| ince_spsa | 11.062 ± 0.830 | +6.9 | +4.4 | 20 | 11.082 | +6.4 (6/4) | 18 | 1.19/1.35 | 7.5 | 0 | eğitimde güvensiz deney ort 7 (%0.0) |

## E8 motor

| yöntem | eğitim ort ± std | ebeveyne göre % | aşamalıya göre % | açık kapanma % (ort.) | zarf ort | zarfta ebeveyne göre % (+/−) | zarf açık kapanma % | zarfta en kötü oran ort/maks | zarfta oran>1.15 payı % | zarfta güvensiz |
|---|---|---|---|---|---|---|---|---|---|---|
| ortak_pso6 | 0.020 ± 0.004 | -8.8 | -8.5 | -2841 | 0.021 | -13.2 (7/3) | -2164 | 1.98/9.14 | 20.1 | 0 | eğitimde güvensiz deney ort 549 (%1.8) |
| ince | 0.019 ± 0.000 | +1.0 | +1.2 | 310 | 0.019 | +1.4 (10/0) | 233 | 1.02/1.03 | 0.0 | 0 | eğitimde güvensiz deney ort 547 (%3.6) |
| ince_spsa | 0.019 ± 0.000 | -0.2 | +0.0 | -80 | 0.019 | -0.2 (2/7) | -43 | 1.02/1.03 | 0.0 | 0 | eğitimde güvensiz deney ort 8 (%0.1) |

## E8 cstr

| yöntem | eğitim ort ± std | ebeveyne göre % | aşamalıya göre % | açık kapanma % (ort.) | zarf ort | zarfta ebeveyne göre % (+/−) | zarf açık kapanma % | zarfta en kötü oran ort/maks | zarfta oran>1.15 payı % | zarfta güvensiz |
|---|---|---|---|---|---|---|---|---|---|---|
| ortak_pso6 | 0.715 ± 0.032 | +35.4 | +25.6 | 95 | 0.780 | +24.3 (10/0) | 75 | 1.52/2.90 | 4.5 | 0 | eğitimde güvensiz deney ort 1870 (%3.9) |
| ince | 0.732 ± 0.042 | +33.9 | +23.9 | 91 | 0.782 | +24.1 (10/0) | 75 | 1.61/2.45 | 2.4 | 0 | eğitimde güvensiz deney ort 1556 (%6.5) |
| ince_spsa | 0.842 ± 0.067 | +23.9 | +12.5 | 64 | 0.873 | +15.2 (10/0) | 46 | 1.23/1.56 | 3.8 | 0 | eğitimde güvensiz deney ort 8 (%0.0) |
