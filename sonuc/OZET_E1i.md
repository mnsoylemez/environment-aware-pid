# E1 özet (istatistik_ana.py)

## dizel  (lambda=0.5, 8 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 7.093 | | 6.011 | |
| spsa_b | 3.980 ± 0.728 | 3.957 | 3.949 | 3.960 |
| spsa_c | 2.015 ± 0.208 | 2.018 | 1.896 | 1.894 |
| pso_b | 1.313 ± 0.044 | 1.297 | 1.297 | 1.280 |
| pso_c | 1.077 ± 0.078 | 1.092 | 1.113 | 1.090 |
| pso_b6 | 1.303 ± 0.039 | 1.278 | 1.292 | 1.268 |
| spsa_b2 | 3.608 ± 0.784 | 3.617 | 3.639 | 3.646 |
| ortak | 2.562 ± 0.845 | 2.295 | 2.405 | 2.137 |
| ortak_alfasiz | 5.263 ± 0.276 | 5.216 | 4.248 | 4.189 |
| pso_c_korumali | 1.077 ± 0.078 | 1.092 | 1.113 | 1.090 |
| spsa_c_korumali | 2.015 ± 0.208 | 2.018 | 1.896 | 1.894 |
| retune (d) | 0.833 | | 0.848 (64 nokta) | |
| gs_egitim | 0.833 | | 1.298 | |
| gs_izgara | 0.954 | | 1.049 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +48.4 ± 6.9 | +50.4 | [+44.0, +52.1] | 1.9e-06 | 0.002 | 10/0 |
| pso_c|pso_b | +18.0 ± 4.9 | +19.0 | [+15.1, +20.8] | 9.7e-07 | 0.002 | 10/0 |
| pso_c|pso_b6 | +17.3 ± 5.0 | +16.5 | [+14.5, +20.3] | 1.6e-06 | 0.002 | 10/0 |
| spsa_c|spsa_b2 | +42.7 ± 8.0 | +41.7 | [+37.8, +47.2] | 1.8e-05 | 0.002 | 10/0 |
| ortak|ortak_alfasiz | +51.1 ± 17.4 | +55.9 | [+39.4, +58.2] | 6.8e-06 | 0.002 | 10/0 |
| zarf pso_c|pso_b | +14.1 ± 6.6 | +15.9 | [+9.6, +17.0] | 9.7e-05 | 0.0039 | 9/1 |
| zarf spsa_c|spsa_b | +50.7 ± 9.5 | +54.2 | [+44.4, +55.4] | 2.4e-06 | 0.002 | 10/0 |
| pso_c korumali|pso_b | +18.0 ± 4.9 | +19.0 | [+15.2, +20.9] | 9.7e-07 | 0.002 | 10/0 |
| zarf pso_c korumali|pso_b | +14.1 ± 6.6 | +15.9 | [+9.6, +17.0] | 9.7e-05 | 0.0039 | 9/1 |
| spsa_c korumali|spsa_b | +48.4 ± 6.9 | +50.4 | [+44.1, +52.1] | 1.9e-06 | 0.002 | 10/0 |
| zarf spsa_c korumali|spsa_b | +50.7 ± 9.5 | +54.2 | [+44.5, +55.3] | 2.4e-06 | 0.002 | 10/0 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.58x, medyan 1.56x. Kapanan kesir: ortalamalarla %49.1, medyanlarla %44.1, tohum medyanı %50.2; zarf(64) ortalamalarla %40.5, medyanlarla %45.2; çizelge (ızgara) %55.5, çizelge (eğitim noktaları) %3.0.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 1/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 1/10, ortak 0/10; ZN en büyük 1.015
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10
Zarfta en kötü oran (tohum bazında): [3.89, 1.49, 1.41, 1.36, 1.8, 1.36, 1.3, 1.29, 1.48, 1.16]; oran>1.15 payı: [0.27, 0.004, 0.008, 0.023, 0.039, 0.023, 0.016, 0.023, 0.078, 0.004]

## isitici  (lambda=0.5, 6 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 25.457 | | 20.333 | |
| spsa_b | 15.428 ± 5.331 | 13.294 | 14.165 | 12.663 |
| spsa_c | 13.351 ± 3.117 | 11.829 | 13.504 | 12.018 |
| pso_b | 11.899 ± 0.273 | 11.893 | 11.870 | 11.727 |
| pso_c | 11.580 ± 0.285 | 11.615 | 11.787 | 11.791 |
| pso_b6 | 11.898 ± 0.271 | 11.893 | 11.871 | 11.721 |
| spsa_b2 | 15.181 ± 5.453 | 12.889 | 14.036 | 12.780 |
| ortak | 11.684 ± 1.988 | 12.021 | 11.724 | 11.984 |
| ortak_alfasiz | 17.533 ± 3.533 | 17.394 | 14.318 | 13.741 |
| pso_c_korumali | 11.580 ± 0.285 | 11.615 | 11.787 | 11.791 |
| spsa_c_korumali | 13.351 ± 3.117 | 11.829 | 13.504 | 12.018 |
| retune (d) | 7.656 | | 7.612 (64 nokta) | |
| gs_egitim | 7.656 | | 9.226 | |
| gs_izgara | 8.875 | | 9.495 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +11.1 ± 8.7 | +9.2 | [+6.2, +16.3] | 0.019 | 0.0039 | 9/1 |
| pso_c|pso_b | +2.6 ± 3.1 | +2.5 | [+0.8, +4.4] | 0.023 | 0.027 | 7/3 |
| pso_c|pso_b6 | +2.6 ± 3.1 | +2.5 | [+0.8, +4.4] | 0.023 | 0.027 | 7/3 |
| spsa_c|spsa_b2 | +9.2 ± 10.5 | +6.9 | [+3.3, +15.5] | 0.046 | 0.037 | 8/2 |
| ortak|ortak_alfasiz | +31.8 ± 14.1 | +35.1 | [+23.2, +39.5] | 0.00018 | 0.002 | 10/0 |
| zarf pso_c|pso_b | +0.7 ± 2.4 | -0.4 | [-0.7, +2.2] | 0.41 | 0.77 | 4/6 |
| zarf spsa_c|spsa_b | +4.5 ± 3.0 | +5.2 | [+2.7, +6.2] | 0.0014 | 0.0039 | 9/1 |
| pso_c korumali|pso_b | +2.6 ± 3.1 | +2.5 | [+0.8, +4.4] | 0.023 | 0.027 | 7/3 |
| zarf pso_c korumali|pso_b | +0.7 ± 2.4 | -0.4 | [-0.7, +2.2] | 0.41 | 0.77 | 4/6 |
| spsa_c korumali|spsa_b | +11.1 ± 8.7 | +9.2 | [+6.2, +16.4] | 0.019 | 0.0039 | 9/1 |
| zarf spsa_c korumali|spsa_b | +4.5 ± 3.0 | +5.2 | [+2.7, +6.2] | 0.0014 | 0.0039 | 9/1 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.55x, medyan 1.55x. Kapanan kesir: ortalamalarla %7.5, medyanlarla %6.6, tohum medyanı %7.0; zarf(64) ortalamalarla %1.4, medyanlarla %-1.8; çizelge (ızgara) %55.6, çizelge (eğitim noktaları) %62.7.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10; ZN en büyük 1.000
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10
Zarfta en kötü oran (tohum bazında): [1.28, 1.28, 1.3, 1.19, 1.28, 1.08, 1.29, 1.0, 1.2, 1.35]; oran>1.15 payı: [0.121, 0.129, 0.18, 0.062, 0.172, 0.0, 0.129, 0.0, 0.062, 0.191]

## motor  (lambda=0.7, 5 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 0.951 | | 0.951 | |
| spsa_b | 0.207 ± 0.156 | 0.236 | 0.208 | 0.237 |
| spsa_c | 0.206 ± 0.156 | 0.234 | 0.205 | 0.233 |
| pso_b | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| pso_c | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| pso_b6 | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| spsa_b2 | 0.191 ± 0.143 | 0.227 | 0.192 | 0.228 |
| ortak | 0.214 ± 0.135 | 0.220 | 0.206 | 0.207 |
| ortak_alfasiz | 0.195 ± 0.092 | 0.215 | 0.196 | 0.216 |
| pso_c_korumali | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| spsa_c_korumali | 0.206 ± 0.156 | 0.234 | 0.205 | 0.233 |
| retune (d) | 0.019 | | 0.019 (64 nokta) | |
| gs_egitim | 0.019 | | 0.019 | |
| gs_izgara | 0.019 | | 0.019 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +1.1 ± 1.5 | +0.9 | [+0.4, +2.1] | 0.012 | 0.0039 | 9/0 |
| pso_c|pso_b | -0.2 ± 0.2 | -0.4 | [-0.4, -0.1] | 0.0024 | 0.02 | 2/7 |
| pso_c|pso_b6 | -0.2 ± 0.2 | -0.4 | [-0.4, -0.1] | 0.0024 | 0.02 | 2/8 |
| spsa_c|spsa_b2 | -5.3 ± 15.1 | +0.0 | [-15.4, +0.9] | 0.25 | 0.43 | 5/4 |
| ortak|ortak_alfasiz | -11.9 ± 55.4 | +2.7 | [-48.4, +9.5] | 0.59 | 0.32 | 7/3 |
| zarf pso_c|pso_b | -0.2 ± 0.2 | -0.3 | [-0.3, -0.1] | 0.0064 | 0.02 | 2/7 |
| zarf spsa_c|spsa_b | +1.9 ± 2.2 | +1.4 | [+0.8, +3.3] | 0.0085 | 0.0039 | 9/0 |
| pso_c korumali|pso_b | -0.2 ± 0.2 | -0.4 | [-0.4, -0.1] | 0.0024 | 0.02 | 2/7 |
| zarf pso_c korumali|pso_b | -0.2 ± 0.2 | -0.3 | [-0.3, -0.1] | 0.0064 | 0.02 | 2/7 |
| spsa_c korumali|spsa_b | +1.1 ± 1.5 | +0.9 | [+0.4, +2.1] | 0.012 | 0.0039 | 9/0 |
| zarf spsa_c korumali|spsa_b | +1.9 ± 2.2 | +1.4 | [+0.8, +3.3] | 0.0085 | 0.0039 | 9/0 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.00x, medyan 1.00x. Kapanan kesir: ortalamalarla %-79.9, medyanlarla %-115.6, tohum medyanı %-115.6; zarf(64) ortalamalarla %-42.7, medyanlarla %-60.5; çizelge (ızgara) %99.9, çizelge (eğitim noktaları) %-75.0.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10; ZN en büyük 0.996
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10
Zarfta en kötü oran (tohum bazında): [1.03, 1.0, 1.03, 1.03, 1.03, 1.03, 1.03, 1.0, 1.03, 1.0]; oran>1.15 payı: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

## cstr  (lambda=0.5, 8 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 4.319 | | 4.116 | |
| spsa_b | 1.197 ± 0.059 | 1.212 | 1.088 | 1.091 |
| spsa_c | 0.992 ± 0.136 | 1.029 | 1.028 | 1.068 |
| pso_b | 1.107 ± 0.008 | 1.107 | 1.031 | 1.029 |
| pso_c | 0.965 ± 0.063 | 0.951 | 1.000 | 0.990 |
| pso_b6 | 1.107 ± 0.009 | 1.107 | 1.029 | 1.029 |
| spsa_b2 | 1.180 ± 0.049 | 1.185 | 1.071 | 1.082 |
| ortak | 1.580 ± 0.632 | 1.935 | 1.797 | 2.042 |
| ortak_alfasiz | 1.803 ± 0.375 | 1.802 | 1.680 | 1.776 |
| pso_c_korumali | 0.965 ± 0.063 | 0.951 | 1.000 | 0.990 |
| spsa_c_korumali | 0.992 ± 0.136 | 1.029 | 1.028 | 1.068 |
| retune (d) | 0.693 | | 0.696 (64 nokta) | |
| gs_egitim | 0.693 | | 0.826 | |
| gs_izgara | 0.693 | | 0.696 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +17.3 ± 8.6 | +15.7 | [+12.2, +22.2] | 9.5e-05 | 0.0039 | 9/0 |
| pso_c|pso_b | +12.9 ± 5.3 | +14.0 | [+9.4, +15.6] | 2.9e-05 | 0.0039 | 9/0 |
| pso_c|pso_b6 | +12.9 ± 5.3 | +13.9 | [+9.4, +15.5] | 2.9e-05 | 0.0039 | 9/1 |
| spsa_c|spsa_b2 | +16.1 ± 9.4 | +14.0 | [+10.6, +21.5] | 0.00033 | 0.0039 | 9/1 |
| ortak|ortak_alfasiz | +15.1 ± 22.7 | +7.7 | [+1.9, +28.7] | 0.071 | 0.23 | 5/5 |
| zarf pso_c|pso_b | +3.0 ± 2.3 | +3.6 | [+1.6, +4.2] | 0.0028 | 0.012 | 8/1 |
| zarf spsa_c|spsa_b | +5.7 ± 7.5 | +3.2 | [+1.7, +10.5] | 0.037 | 0.02 | 8/1 |
| pso_c korumali|pso_b | +12.9 ± 5.3 | +14.0 | [+9.4, +15.6] | 2.9e-05 | 0.0039 | 9/0 |
| zarf pso_c korumali|pso_b | +3.0 ± 2.3 | +3.6 | [+1.6, +4.2] | 0.0028 | 0.012 | 8/1 |
| spsa_c korumali|spsa_b | +17.3 ± 8.6 | +15.7 | [+12.1, +22.3] | 9.5e-05 | 0.0039 | 9/0 |
| zarf spsa_c korumali|spsa_b | +5.7 ± 7.5 | +3.2 | [+1.7, +10.5] | 0.037 | 0.02 | 8/1 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.60x, medyan 1.60x. Kapanan kesir: ortalamalarla %34.4, medyanlarla %37.8, tohum medyanı %37.3; zarf(64) ortalamalarla %8.4, medyanlarla %11.0; çizelge (ızgara) %100.1, çizelge (eğitim noktaları) %62.0.
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10
Zarfta en kötü oran (tohum bazında): [1.46, 1.37, 1.0, 1.41, 1.31, 1.15, 1.55, 2.27, 1.42, 1.44]; oran>1.15 payı: [0.094, 0.078, 0.0, 0.137, 0.184, 0.008, 0.219, 0.16, 0.035, 0.098]
