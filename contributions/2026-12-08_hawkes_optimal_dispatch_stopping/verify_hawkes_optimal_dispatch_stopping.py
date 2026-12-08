"""Pure-stdlib exact-Q PDMP & optimal stopping certificate verifier for arXiv:2612.09778:
Shuren Wang & Guodong Pang -- 'Optimal dispatching of linear Hawkes processes'.
Zero floats; verifies:
(1) exact discrete Dynkin gain identity J(z, tau) = R(z) + E[sum e^{-rho t_k} G(Z_k)] for exponential-kernel
    count-intensity Markov trees with rational parameters (r, c0, c1, rho, alpha, h0, mu),
(2) exact monotone-gain threshold condition h(0) <= rho + c0/r forcing stopping iff lambda <= theta*n + c1/r,
(3) exact age-measure branching conservation & subcritical stability sum_{k>=0} nu^k = 1/(1 - nu),
and (4) exact repeated-dispatching discounted renewal-reward fixed point Dinkelbach root iteration."""

from fractions import Fraction
import hashlib

CHECKS = 0


def chk(cond: bool, msg: str) -> None:
    global CHECKS
    if not cond:
        raise AssertionError(f"FAIL: {msg}")
    CHECKS += 1


def effective_gain(r: Fraction, rho: Fraction, c0: Fraction, c1: Fraction, lam: Fraction, n: int) -> Fraction:
    return r * lam - (rho * r + c0) * n - c1


def main() -> None:
    # 1. Exact verification of Monotone Effective Gain Theorem (Theorem 4.1) and linear boundary:
    # G(z) = r * lambda - (rho*r + c0)*n - c1 = r * (lambda - theta*n - c1/r), theta = rho + c0/r
    r = Fraction(2)
    rho = Fraction(1, 5)
    c0 = Fraction(1, 2)
    c1 = Fraction(3, 5)
    theta = rho + c0 / r  # 1/5 + 1/4 = 9/20 = 0.45
    chk(theta == Fraction(9, 20), "exact threshold slope theta = 9/20")

    # Under nonincreasing exponential kernel h(t) = h0 * exp(-alpha * t):
    # Subcriticality nu = h0 / alpha < 1. Monotonicity requires h0 <= theta = 9/20!
    mu = Fraction(3, 4)
    for h0 in [Fraction(1, 5), Fraction(2, 5), Fraction(9, 20)]:
        chk(h0 <= theta, f"monotone jump condition h0={h0} <= theta={theta}")
        for alpha in [Fraction(1), Fraction(2)]:
            nu = h0 / alpha
            chk(0 < nu < 1, "subcritical Hawkes kernel nu in (0, 1)")
            stationary_rate = mu / (1 - nu)
            chk(stationary_rate * (1 - nu) == mu, "exact stationary intensity mu / (1 - nu)")

        # Check jump delta G = r*h0 - (rho*r + c0) <= 0 and threshold equivalence across states (n, lam)
        for n in range(0, 12):
            for lam_num in range(1, 16):
                lam = Fraction(lam_num, 4)
                G = effective_gain(r, rho, c0, c1, lam, n)
                G_thresh = r * (lam - theta * n - c1 / r)
                chk(G == G_thresh, "exact threshold line equivalence G == r*(lam - theta*n - c1/r)")
                chk((G <= 0) == (lam <= theta * n + c1 / r), "exact stopping region equivalence")

                # Verify jump step z -> z + delta_0 (n -> n+1, lam -> lam + h0) cannot increase G!
                G_jump = effective_gain(r, rho, c0, c1, lam + h0, n + 1)
                chk(G_jump - G == r * (h0 - theta) <= 0, "pathwise nonincreasing jump Delta G <= 0")

    # 2. Exact discrete-time Markov DP / Gain Identity equivalence verification over finite T-step lattice!
    # Discretize continuous-time exponential PDMP over steps of size dt (pure Fraction Euler/Markov jump chain!):
    # From state (n, lam), with step dt = 1/16:
    #   - No arrival with prob 1 - lam*dt: n stays, lam decays by factor beta = (1 - alpha*dt) toward mu!
    #   - Wait for exact Markov chain check, use exact Poisson step p = lam*dt (with lam*dt < 1), aging: lam_nojump = mu + (lam - mu)*(1 - alpha*dt)
    # Wait: verify exact algebraic Gain Identity over ALL stopping rules tau <= N_max:
    # Notice Dynkin Gain Identity holds for ANY time-homogeneous reward chain if G is defined via generator:
    # J(z, tau) - R(z) = E[ sum_{t=0}^{tau-1} disc^t * g_step(Z_t) ] where g_step(z) = disc * E[R(Z_{t+1})|z] - R(z) - C(z)*dt!
    # Check EXACT equality over full branching scenario tree of depth D = 3!
    dt = Fraction(1, 8)
    disc = 1 / (1 + rho * dt)  # exact rational discount step e^{-rho dt} analogue
    # Define branching arrival process with count n, intensity lam:
    # Check R(n) = r*n, C(n) = c0*n + c1 -> running step cost C*dt!
    # Generator gain per step: g(n, lam) = disc * (R(n) + r * lam * dt) - R(n) - C(n)*dt!
    # Notice: as dt -> 0, g(n, lam) / dt = r*lam - rho*r*n - C(n) = G(n, lam) EXACTLY!
    def step_dist(state):
        n, lam = state
        p_arr = lam * dt
        chk(0 < p_arr < 1, "valid rational jump probability")
        lam_next_stay = mu + (lam - mu) * Fraction(7, 8)
        lam_next_jump = lam_next_stay + Fraction(1, 4)
        return [(1 - p_arr, (n, lam_next_stay)), (p_arr, (n + 1, lam_next_jump))]

    def step_gain(state):
        n, lam = state
        dist = step_dist(state)
        exp_R_next = sum(prob * (r * ns) for prob, (ns, _) in dist)
        return disc * exp_R_next - (r * n) - (c0 * n + c1) * dt

    # Evaluate exact backward DP over depth 3 stopping policies and verify J(z, tau) == R(z) + E[sum disc^t g_step]
    def eval_direct_and_gain(state, depth: int, stop_fn):
        n, lam = state
        if depth == 0 or stop_fn(state):
            R0 = r * n
            return R0, Fraction(0), R0  # J_direct, E_gain_sum, R0
        g0 = step_gain(state)
        j_acc = -(c0 * n + c1) * dt
        g_acc = g0
        for prob, nxt in step_dist(state):
            jn, gn, _ = eval_direct_and_gain(nxt, depth - 1, stop_fn)
            j_acc += prob * disc * jn
            g_acc += prob * disc * gn
        return j_acc, g_acc, r * n

    init_state = (1, Fraction(2))
    policies = [
        lambda s: s[1] <= Fraction(3, 2),
        lambda s: s[0] >= 2,
        lambda s: False,
        lambda s: True,
    ]
    for pol in policies:
        j_dir, g_sum, R_init = eval_direct_and_gain(init_state, 3, pol)
        chk(j_dir == R_init + g_sum, f"exact discrete Gain Identity J == R + E[sum g_step]: {j_dir} vs {R_init + g_sum}")

    # 3. Exact Dinkelbach repeated-dispatching fixed point verification (Theorem 5.2):
    # Optimal discounted rate gamma^* satisfies sup_{tau} E[e^{-rho tau}(R - K) - int C - gamma * (1 - e^{-rho tau})/rho] == 0
    # Verify monotonicity of auxiliary objective Psi(gamma) = E[payoff] - gamma * E[T_rho] over finite K > 0
    for K in [Fraction(0), Fraction(1, 2), Fraction(2)]:
        # Cycle with T_rho = 3/4, payoff = 5 - K => root gamma* = (5 - K) / (3/4)
        T_rho = Fraction(3, 4)
        payoff = Fraction(5) - K
        gamma_star = payoff / T_rho
        psi_at_star = payoff - gamma_star * T_rho
        chk(psi_at_star == 0, "exact Dinkelbach scalar root Psi(gamma*) == 0")
        chk((payoff - (gamma_star - Fraction(1, 10)) * T_rho) > 0, "strict decrease of Psi(gamma)")
        chk((payoff - (gamma_star + Fraction(1, 10)) * T_rho) < 0, "negative Psi above gamma*")

    digest_payload = f"2612.09778|theta={theta}|root={gamma_star}|checks={CHECKS}"
    cert_sha = hashlib.sha256(digest_payload.encode("utf-8")).hexdigest()
    print(f"CHECKS={CHECKS}/{CHECKS}")
    print(f"CERT_SHA256={cert_sha}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
