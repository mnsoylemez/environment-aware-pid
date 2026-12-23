#!/bin/bash
# Runs every experiment of the revised manuscript, one after another (never in parallel).
# Each run writes its own log to ../sonuc/gunluk_<experiment>_<arguments>.log
cd "$(dirname "$0")"
export PYTHONIOENCODING=utf-8
kos() { ad="$(basename $1 .py | sed 's/deney_//')_$(echo ${@:2} | tr ' ' '_')"; echo "== $* $(date +%H:%M:%S)"; python "$@" > "../sonuc/gunluk_$ad.log" 2>&1 || echo "ERROR: $*"; }

for p in gonderilen izlemeli; do for v in dizel isitici motor cstr; do kos deney_ana.py $v $p; done; done
python istatistik_ana.py > ../sonuc/gunluk_istatistik.log 2>&1
python istatistik_ana.py i > ../sonuc/gunluk_istatistik_i.log 2>&1
for p in gonderilen izlemeli; do for v in dizel isitici motor; do kos deney_kararlilik.py $v $p; done; done
for v in dizel isitici motor cstr; do kos deney_guvenlik.py $v; done
for v in dizel isitici motor cstr; do kos deney_guvenlik_spsa.py $v; done
for v in dizel isitici motor cstr; do kos deney_dayaniklilik.py $v izlemeli; done
for v in dizel cstr isitici motor; do kos deney_duyarlilik.py $v izlemeli; done
for v in dizel isitici motor cstr; do kos deney_ince.py $v izlemeli; done
python deney_isitici_ideal.py izlemeli
kos deney_yapi.py dizel izlemeli
export EAAI_HAFIF=1
kos deney_yapi.py isitici izlemeli
kos deney_yapi.py cstr izlemeli
unset EAAI_HAFIF
kos deney_karsit.py dizel izlemeli
kos deney_karsit.py cstr izlemeli
kos deney_karsit.py dizel gonderilen
python ozet_ek.py
python tablo.py
python sekil.py
echo "DONE $(date +%H:%M:%S)"
