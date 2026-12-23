"""makale_sim.py — ASJC makalesinin resmi simülatörü.
KAYNAK: gönderilen makalenin benzetim betiği run_sim_py.py (AYNEN; yalnız vaka/figür/main kısımları çıkarıldı).
Bu dosyayı DÜZENLEMEYİN — makale ile bire birlik buradan gelir.
"""
import numpy as np

RNG = np.random.default_rng(42)

# ── plant simulations ────────────────────────────────────────────────────────

def simulate_fopdt(Kp, Ki, Kd, Kproc, tau, L, t, sp, dt):
    N = len(t)
    y = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    integral_e = 0.0; prev_e = 0.0
    delay = round(L / dt)
    u_del = np.zeros(N + delay)
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        integral_e = np.clip(integral_e + e[k]*dt, -10, 10)
        deriv = (e[k] - prev_e) / dt
        u[k] = np.clip(Kp*e[k] + Ki*integral_e + Kd*deriv, -1, 2)
        u_del[k + delay] = u[k]
        u_act = u_del[k] if k < N else 0.0
        y[k] = y[k-1] + ((-y[k-1] + Kproc*u_act) / tau) * dt
        prev_e = e[k]
    return y, u, e, t

def simulate_second_order(Kp, Ki, Kd, Kh, tau1, tau2, t, sp, dt):
    N = len(t)
    y = np.zeros(N); x1 = np.zeros(N)
    u = np.zeros(N); e = np.zeros(N)
    integral_e = 0.0; prev_e = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        integral_e = np.clip(integral_e + e[k]*dt, -20, 20)
        deriv = (e[k] - prev_e) / dt
        u[k] = np.clip(Kp*e[k] + Ki*integral_e + Kd*deriv, -1, 2)
        x1[k] = x1[k-1] + ((-x1[k-1] + Kh*u[k]) / tau1) * dt
        y[k]  = y[k-1]  + ((-y[k-1]  + x1[k])   / tau2) * dt
        prev_e = e[k]
    return y, u, e, t

def simulate_underdamped(Kp, Ki, Kd, Km, wn, zeta, t, sp, dt):
    N = len(t)
    y = np.zeros(N); u = np.zeros(N); e = np.zeros(N)
    integral_e = 0.0; prev_e = 0.0; ydot = 0.0
    for k in range(1, N):
        e[k] = sp[k] - y[k-1]
        integral_e = np.clip(integral_e + e[k]*dt, -5, 5)
        deriv = (e[k] - prev_e) / dt
        u[k] = np.clip(Kp*e[k] + Ki*integral_e + Kd*deriv, -2, 2)
        yddot = Km*wn**2*u[k] - 2*zeta*wn*ydot - wn**2*y[k-1]
        ydot  = ydot + yddot*dt
        y[k]  = y[k-1] + ydot*dt
        prev_e = e[k]
        if abs(y[k]) > 100:
            y[k:] = np.nan; break
    return y, u, e, t

# ── controller evaluation ────────────────────────────────────────────────────

def evaluate_controller(theta, plant_func, env, env_refs, env_ranges, m, weights, use_env):
    Kp_b, Ki_b, Kd_b = theta[0], theta[1], theta[2]
    if use_env and m > 0:
        denv = (env - env_refs) / (env_ranges + 1e-10)
        ap = theta[3      : 3+m]
        ai = theta[3+m    : 3+2*m]
        ad = theta[3+2*m  : 3+3*m]
        # Correction clamped to [0.3, 2.5]: gains cannot change by more than
        # a factor of ~2.5 from nominal, preventing instability in sensitive plants.
        Kp = Kp_b * np.clip(1 + np.dot(ap, denv), 0.3, 2.5)
        Ki = Ki_b * np.clip(1 + np.dot(ai, denv), 0.3, 2.5)
        Kd = Kd_b * np.clip(1 + np.dot(ad, denv), 0.3, 2.5)
    else:
        Kp, Ki, Kd = Kp_b, Ki_b, Kd_b
    Kp = max(0.001, Kp); Ki = max(0.001, Ki); Kd = max(0.0, Kd)
    y, u, e, t = plant_func(Kp, Ki, Kd, env)
    dt = t[1] - t[0]
    if np.any(np.isnan(y)) or np.any(np.abs(y) > 10):
        return y, u, 1e6, np.array([1e6, 1e6, t[-1], 1e6])
    ISE = np.sum(e**2) * dt
    OS  = max(0.0, (np.max(y) - 1.0))
    settled = np.abs(y - 1.0) < 0.02
    outside = np.where(~settled)[0]
    ts = t[outside[-1]] if len(outside) > 0 else 0.0
    CE = np.sum(u**2) * dt
    J = weights[0]*ISE + weights[1]*OS**2 + weights[2]*ts + weights[3]*CE
    return y, u, J, np.array([ISE, OS, ts, CE])

# ── SPSA training ────────────────────────────────────────────────────────────

def _composite_J(theta, plant_func, env_arr, env_refs, env_ranges,
                  m, weights, use_env, lam):
    """J_train = (1-lam)*mean(J) + lam*max(J) across all env conditions."""
    vals = np.array([
        evaluate_controller(theta, plant_func, e, env_refs, env_ranges, m, weights, use_env)[2]
        for e in env_arr
    ])
    vals = np.where(np.isfinite(vals), vals, 1e6)
    return (1 - lam) * np.mean(vals) + lam * np.max(vals)

def train_pid(theta0, plant_func, env_cond, env_refs, env_ranges,
              m, weights, spsa, lb, ub, max_iter, use_env, worst_case_lam=0.5):
    """SPSA training. worst_case_lam=0: pure mean, 1: pure worst-case."""
    lb = np.array(lb, float); ub = np.array(ub, float)
    theta = np.array(theta0, float)
    theta_best = theta.copy(); cost_best = np.inf
    hist = np.zeros(max_iter)
    if not use_env:
        lb[3:] = 0; ub[3:] = 0
    env_arr = np.atleast_2d(env_cond)
    multi = len(env_arr) > 1

    for k in range(1, max_iter+1):
        ak = spsa['a'] / (spsa['A'] + k)**spsa['rho']
        ck = spsa['c'] / k**spsa['gamma']
        delta = 2*(RNG.random(len(theta)) > 0.5) - 1.0
        if not use_env: delta[3:] = 0.0
        tp = np.clip(theta + ck*delta, lb, ub)
        tm = np.clip(theta - ck*delta, lb, ub)

        if multi:
            # Evaluate at ALL conditions; use minimax composite objective
            # so no single condition is sacrificed for the average.
            Jp = _composite_J(tp, plant_func, env_arr, env_refs, env_ranges, m, weights, use_env, worst_case_lam)
            Jm = _composite_J(tm, plant_func, env_arr, env_refs, env_ranges, m, weights, use_env, worst_case_lam)
        else:
            env = env_arr[0]
            _, _, Jp, _ = evaluate_controller(tp, plant_func, env, env_refs, env_ranges, m, weights, use_env)
            _, _, Jm, _ = evaluate_controller(tm, plant_func, env, env_refs, env_ranges, m, weights, use_env)
            Jp = 1e6 if not np.isfinite(Jp) else Jp
            Jm = 1e6 if not np.isfinite(Jm) else Jm

        g = np.clip((Jp - Jm) / (2*ck*delta + 1e-10), -10, 10)
        tn = np.clip(theta - ak*g, lb, ub)

        if multi:
            Jn = _composite_J(tn, plant_func, env_arr, env_refs, env_ranges, m, weights, use_env, worst_case_lam)
        else:
            _, _, Jn, _ = evaluate_controller(tn, plant_func, env_arr[0], env_refs, env_ranges, m, weights, use_env)

        if np.isfinite(Jn):
            theta = tn
            if Jn < cost_best:
                cost_best = Jn; theta_best = tn.copy()
        hist[k-1] = cost_best
    return theta_best, hist

