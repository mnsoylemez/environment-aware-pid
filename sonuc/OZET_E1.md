# E1 özet (istatistik_ana.py)

## dizel  (lambda=0.5, 8 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 7.093 | | 6.011 | |
| spsa_b | 5.862 ± 1.203 | 6.325 | 6.006 | 6.726 |
| spsa_c | 5.009 ± 1.495 | 5.265 | 5.015 | 5.429 |
| pso_b | 1.824 ± 1.619 | 1.314 | 1.853 | 1.291 |
| pso_c | 1.572 ± 1.683 | 1.013 | 1.710 | 1.102 |
| pso_b6 | 1.818 ± 1.621 | 1.313 | 1.846 | 1.288 |
| spsa_b2 | 5.223 ± 1.957 | 5.920 | 5.368 | 6.124 |
| ortak | 4.358 ± 1.529 | 4.523 | 4.533 | 4.356 |
| ortak_alfasiz | 6.950 ± 1.250 | 7.049 | 6.668 | 6.926 |
| pso_c_korumali | 1.564 ± 1.685 | 1.013 | 1.688 | 1.102 |
| spsa_c_korumali | 5.009 ± 1.495 | 5.265 | 5.015 | 5.429 |
| retune (d) | 0.835 | | 0.851 (64 nokta) | |
| gs_egitim | 0.835 | | 1.305 | |
| gs_izgara | 0.962 | | 1.049 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +15.9 ± 10.4 | +11.7 | [+10.1, +22.2] | 0.00035 | 0.002 | 10/0 |
| pso_c|pso_b | +18.7 ± 12.0 | +21.9 | [+11.0, +25.0] | 0.00045 | 0.0039 | 9/1 |
| pso_c|pso_b6 | +18.3 ± 12.0 | +21.8 | [+10.7, +24.8] | 0.00054 | 0.0059 | 9/1 |
| spsa_c|spsa_b2 | -3.7 ± 32.4 | +7.1 | [-25.4, +12.9] | 0.45 | 0.43 | 8/2 |
| ortak|ortak_alfasiz | +38.0 ± 16.9 | +42.6 | [+27.6, +47.5] | 6.9e-05 | 0.002 | 10/0 |
| zarf pso_c|pso_b | +10.7 ± 11.3 | +14.6 | [+3.2, +16.2] | 0.012 | 0.049 | 9/1 |
| zarf spsa_c|spsa_b | +18.1 ± 15.1 | +8.5 | [+9.8, +27.4] | 0.004 | 0.002 | 10/0 |
| pso_c korumali|pso_b | +19.3 ± 10.7 | +21.9 | [+12.5, +25.1] | 0.00013 | 0.0039 | 9/0 |
| zarf pso_c korumali|pso_b | +12.5 ± 6.9 | +14.6 | [+8.1, +16.2] | 0.00015 | 0.0039 | 9/0 |
| spsa_c korumali|spsa_b | +15.9 ± 10.4 | +11.7 | [+10.1, +22.2] | 0.00035 | 0.002 | 10/0 |
| zarf spsa_c korumali|spsa_b | +18.1 ± 15.1 | +8.5 | [+9.9, +27.4] | 0.004 | 0.002 | 10/0 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 2.18x, medyan 1.57x. Kapanan kesir: ortalamalarla %25.5, medyanlarla %62.9, tohum medyanı %61.5; zarf(64) ortalamalarla %14.3, medyanlarla %42.8; çizelge (ızgara) %80.3, çizelge (eğitim noktaları) %56.9.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 10/10, spsa_c 10/10, pso_b 1/10, pso_c 1/10, pso_b6 1/10, spsa_b2 8/10, ortak 8/10; ZN en büyük 1.015
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 10/10, spsa_c 9/10, pso_b 1/10, pso_c 1/10, pso_b6 1/10, spsa_b2 8/10, ortak 8/10
Zarfta en kötü oran (tohum bazında): [1.33, 1.07, 1.51, 1.74, 1.58, 1.76, 1.78, 1.53, 1.52, 1.49]; oran>1.15 payı: [0.059, 0.0, 0.062, 0.055, 0.027, 0.109, 0.52, 0.047, 0.055, 0.031]

## isitici  (lambda=0.5, 6 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 25.457 | | 20.333 | |
| spsa_b | 14.342 ± 4.228 | 12.539 | 13.664 | 12.221 |
| spsa_c | 12.400 ± 2.661 | 11.553 | 12.878 | 11.780 |
| pso_b | 11.804 ± 0.115 | 11.893 | 11.774 | 11.725 |
| pso_c | 11.370 ± 0.206 | 11.247 | 11.606 | 11.469 |
| pso_b6 | 11.805 ± 0.113 | 11.893 | 11.779 | 11.721 |
| spsa_b2 | 14.024 ± 4.356 | 12.082 | 13.445 | 11.824 |
| ortak | 13.012 ± 2.306 | 12.672 | 12.890 | 12.470 |
| ortak_alfasiz | 20.910 ± 8.729 | 15.914 | 18.670 | 15.254 |
| pso_c_korumali | 11.370 ± 0.206 | 11.247 | 11.606 | 11.469 |
| spsa_c_korumali | 12.400 ± 2.661 | 11.553 | 12.878 | 11.780 |
| retune (d) | 7.635 | | 7.560 (64 nokta) | |
| gs_egitim | 7.635 | | 9.241 | |
| gs_izgara | 8.972 | | 9.589 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +11.8 ± 8.8 | +9.9 | [+7.3, +17.6] | 0.013 | 0.002 | 10/0 |
| pso_c|pso_b | +3.7 ± 2.6 | +5.4 | [+2.1, +5.2] | 0.0017 | 0.0098 | 8/2 |
| pso_c|pso_b6 | +3.7 ± 2.6 | +5.4 | [+2.1, +5.2] | 0.0016 | 0.0098 | 8/2 |
| spsa_c|spsa_b2 | +9.4 ± 10.2 | +7.7 | [+4.0, +15.9] | 0.042 | 0.0059 | 9/1 |
| ortak|ortak_alfasiz | +30.2 ± 23.6 | +21.6 | [+16.7, +44.1] | 0.012 | 0.0039 | 9/1 |
| zarf pso_c|pso_b | +1.4 ± 1.3 | +2.2 | [+0.6, +2.1] | 0.0056 | 0.0098 | 8/2 |
| zarf spsa_c|spsa_b | +5.2 ± 4.6 | +5.2 | [+2.7, +8.1] | 0.013 | 0.0059 | 9/1 |
| pso_c korumali|pso_b | +3.7 ± 2.6 | +5.4 | [+2.1, +5.2] | 0.0017 | 0.0098 | 8/2 |
| zarf pso_c korumali|pso_b | +1.4 ± 1.3 | +2.2 | [+0.7, +2.1] | 0.0056 | 0.0098 | 8/2 |
| spsa_c korumali|spsa_b | +11.8 ± 8.8 | +9.9 | [+7.2, +17.5] | 0.013 | 0.002 | 10/0 |
| zarf spsa_c korumali|spsa_b | +5.2 ± 4.6 | +5.2 | [+2.7, +8.1] | 0.013 | 0.0059 | 9/1 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.55x, medyan 1.56x. Kapanan kesir: ortalamalarla %10.4, medyanlarla %15.2, tohum medyanı %15.2; zarf(64) ortalamalarla %3.4, medyanlarla %6.0; çizelge (ızgara) %51.3, çizelge (eğitim noktaları) %59.7.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10; ZN en büyük 1.000
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 0/10
Zarfta en kötü oran (tohum bazında): [1.21, 1.29, 1.2, 1.2, 1.2, 1.2, 1.19, 1.21, 1.28, 1.2]; oran>1.15 payı: [0.105, 0.172, 0.066, 0.07, 0.066, 0.066, 0.051, 0.098, 0.168, 0.07]

## motor  (lambda=0.7, 5 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 0.951 | | 0.951 | |
| spsa_b | 0.149 ± 0.183 | 0.047 | 0.149 | 0.047 |
| spsa_c | 0.148 ± 0.183 | 0.044 | 0.147 | 0.044 |
| pso_b | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| pso_c | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| pso_b6 | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| spsa_b2 | 0.147 ± 0.185 | 0.038 | 0.147 | 0.038 |
| ortak | 0.089 ± 0.119 | 0.042 | 0.079 | 0.040 |
| ortak_alfasiz | 0.127 ± 0.222 | 0.033 | 0.127 | 0.033 |
| pso_c_korumali | 0.019 ± 0.000 | 0.019 | 0.019 | 0.019 |
| spsa_c_korumali | 0.148 ± 0.183 | 0.044 | 0.147 | 0.044 |
| retune (d) | 0.019 | | 0.019 (64 nokta) | |
| gs_egitim | 0.019 | | 0.019 | |
| gs_izgara | 0.019 | | 0.019 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +2.7 ± 6.1 | +0.7 | [+0.5, +6.6] | 0.099 | 0.002 | 10/0 |
| pso_c|pso_b | -0.3 ± 0.2 | -0.4 | [-0.4, -0.2] | 0.0014 | 0.0098 | 2/8 |
| pso_c|pso_b6 | -0.3 ± 0.2 | -0.4 | [-0.4, -0.2] | 0.0014 | 0.0098 | 2/8 |
| spsa_c|spsa_b2 | -6.1 ± 27.4 | +0.4 | [-24.5, +6.0] | 0.67 | 0.38 | 7/3 |
| ortak|ortak_alfasiz | -4.7 ± 37.5 | -1.8 | [-27.9, +15.5] | 0.28 | 1 | 5/5 |
| zarf pso_c|pso_b | -0.3 ± 0.3 | -0.3 | [-0.5, -0.1] | 0.021 | 0.0098 | 2/8 |
| zarf spsa_c|spsa_b | +4.0 ± 8.6 | +1.3 | [+0.8, +9.7] | 0.1 | 0.002 | 10/0 |
| pso_c korumali|pso_b | -0.2 ± 0.2 | -0.4 | [-0.4, -0.1] | 0.0024 | 0.02 | 2/7 |
| zarf pso_c korumali|pso_b | -0.2 ± 0.2 | -0.3 | [-0.3, -0.1] | 0.0064 | 0.02 | 2/7 |
| spsa_c korumali|spsa_b | +2.7 ± 6.1 | +0.7 | [+0.5, +6.6] | 0.099 | 0.002 | 10/0 |
| zarf spsa_c korumali|spsa_b | +4.0 ± 8.6 | +1.3 | [+0.8, +9.7] | 0.1 | 0.002 | 10/0 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.00x, medyan 1.00x. Kapanan kesir: ortalamalarla %-104.4, medyanlarla %-116.2, tohum medyanı %-116.2; zarf(64) ortalamalarla %-63.8, medyanlarla %-64.0; çizelge (ızgara) %99.9, çizelge (eğitim noktaları) %-75.1.
Spektral yarıçap >= 1 olan tohum sayısı (eğitim koşullarının en az birinde): spsa_b 1/10, spsa_c 1/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 1/10, ortak 1/10; ZN en büyük 0.996
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 1/10, spsa_c 1/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 1/10, ortak 1/10
Zarfta en kötü oran (tohum bazında): [1.03, 1.03, 1.03, 1.03, 1.03, 1.03, 1.03, 1.0, 1.03, 1.0]; oran>1.15 payı: [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]

## cstr  (lambda=0.5, 8 eğitim koşulu)

| yöntem | eğitim ort ± std | medyan | zarf ort | zarf medyan |
|---|---|---|---|---|
| zn | 4.319 | | 4.116 | |
| spsa_b | 1.183 ± 0.018 | 1.179 | 1.081 | 1.084 |
| spsa_c | 0.939 ± 0.095 | 0.923 | 0.998 | 0.996 |
| pso_b | 1.109 ± 0.008 | 1.115 | 1.030 | 1.034 |
| pso_c | 1.071 ± 0.428 | 0.936 | 1.205 | 0.995 |
| pso_b6 | 1.110 ± 0.008 | 1.115 | 1.031 | 1.034 |
| spsa_b2 | 1.177 ± 0.010 | 1.175 | 1.079 | 1.083 |
| ortak | 3.120 ± 1.323 | 2.707 | 3.699 | 3.061 |
| ortak_alfasiz | 2.799 ± 2.014 | 2.207 | 2.728 | 2.160 |
| pso_c_korumali | 0.953 ± 0.063 | 0.936 | 1.003 | 0.995 |
| spsa_c_korumali | 0.939 ± 0.095 | 0.923 | 0.998 | 0.996 |
| retune (d) | 0.692 | | 0.693 (64 nokta) | |
| gs_egitim | 0.692 | | 0.841 | |
| gs_izgara | 0.692 | | 0.737 | |

| eşli kıyas | kazanç % ort ± std | medyan | %95 GA | p (t) | p (Wilcoxon) | +/- |
|---|---|---|---|---|---|---|
| spsa_c|spsa_b | +20.6 ± 8.4 | +22.4 | [+15.3, +25.2] | 2.9e-05 | 0.002 | 10/0 |
| pso_c|pso_b | +3.5 ± 38.7 | +16.0 | [-21.4, +16.8] | 0.78 | 0.084 | 9/1 |
| pso_c|pso_b6 | +3.6 ± 38.2 | +16.0 | [-21.1, +16.8] | 0.78 | 0.084 | 9/1 |
| spsa_c|spsa_b2 | +20.2 ± 8.5 | +21.3 | [+14.9, +24.9] | 3.9e-05 | 0.002 | 10/0 |
| ortak|ortak_alfasiz | -28.1 ± 65.1 | -16.8 | [-70.8, +4.0] | 0.56 | 0.38 | 4/6 |
| zarf pso_c|pso_b | -17.2 ± 63.7 | +3.8 | [-58.0, +4.1] | 0.42 | 0.19 | 7/3 |
| zarf spsa_c|spsa_b | +7.7 ± 7.0 | +6.5 | [+3.8, +12.0] | 0.0073 | 0.0039 | 9/1 |
| pso_c korumali|pso_b | +14.1 ± 5.5 | +16.0 | [+10.4, +16.8] | 1.9e-05 | 0.0039 | 9/0 |
| zarf pso_c korumali|pso_b | +2.6 ± 2.9 | +3.8 | [+0.8, +4.2] | 0.018 | 0.027 | 7/2 |
| spsa_c korumali|spsa_b | +20.6 ± 8.4 | +22.4 | [+15.4, +25.3] | 2.9e-05 | 0.002 | 10/0 |
| zarf spsa_c korumali|spsa_b | +7.7 ± 7.0 | +6.5 | [+3.8, +11.9] | 0.0073 | 0.0039 | 9/1 |

Gereklilik açığı (PSO sabit / yeniden ayar): ortalama 1.60x, medyan 1.61x. Kapanan kesir: ortalamalarla %9.2, medyanlarla %42.3, tohum medyanı %42.3; zarf(64) ortalamalarla %-56.0, medyanlarla %9.8; çizelge (ızgara) %86.2, çizelge (eğitim noktaları) %57.7.
İzlemeye göre güvensiz eğitim koşulu olan tohum sayısı: spsa_b 0/10, spsa_c 0/10, pso_b 0/10, pso_c 0/10, pso_b6 0/10, spsa_b2 0/10, ortak 3/10
Zarfta en kötü oran (tohum bazında): [12.7, 2.56, 2.22, 1.4, 1.85, 1.74, 1.87, 1.6, 2.13, 1.3]; oran>1.15 payı: [0.852, 0.184, 0.312, 0.125, 0.18, 0.18, 0.195, 0.129, 0.215, 0.184]
