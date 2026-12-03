"""Exact-Q verifier for average-reward MDP Poisson equation, bias shift invariance & span seminorm (arXiv:2612.02786)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. 2-state ergodic Markov chain P = [[1/4, 3/4], [1/2, 1/2]] with rewards r = [1, 5]:
    # Stationary distribution pi = [2/5, 3/5]; exact average gain g = pi . r = 2/5 + 15/5 = 17/5!
    # Solve Poisson equation g + h = r + P*h with h(0) = 0:
    # 17/5 + 0 = 1 + (3/4)*h(1) => (3/4)*h(1) = 12/5 => h(1) = 16/5!
    # Check state 1: 17/5 + 16/5 = 33/5; RHS = 5 + (1/2)*(16/5) = 5 + 8/5 = 33/5 EXACT!
    P = [[Fraction(1, 4), Fraction(3, 4)], [Fraction(1, 2), Fraction(1, 2)]]
    r = [Fraction(1), Fraction(5)]
    pi = [Fraction(2, 5), Fraction(3, 5)]
    g = pi[0] * r[0] + pi[1] * r[1]
    h = [Fraction(0), Fraction(16, 5)]

    pois_ok = all(g + h[s] == r[s] + P[s][0] * h[0] + P[s][1] * h[1] for s in range(2))
    # Shift h -> h + c*1 preserves Poisson equation AND leaves span ||h||_span = max(h) - min(h) = 16/5 invariant!
    c = Fraction(7, 3)
    hc = [x + c for x in h]
    shift_ok = (all(g + hc[s] == r[s] + P[s][0] * hc[0] + P[s][1] * hc[1] for s in range(2)) and
                (max(hc) - min(hc) == max(h) - min(h) == Fraction(16, 5)))
    ok &= (pois_ok and shift_ok)
    lines.append(f"avg_reward_mdp_poisson: g={g} h={[str(x) for x in h]} span={max(h)-min(h)} shift_inv={shift_ok}")

    # 2. Exact T-step expected cumulative reward deviation bound |E_s[sum_{t=0}^{T-1} r_t] - T*g| <= ||h||_span:
    # By telescoping: E_s[sum_{t=0}^{T-1} (r(s_t) - g)] = h(s) - E_s[h(s_T)] in [-span, +span]!
    span = max(h) - min(h)
    v_cur = [Fraction(0), Fraction(0)]
    tele_ok = True
    for T in range(1, 12):
        v_next = [r[s] + P[s][0] * v_cur[0] + P[s][1] * v_cur[1] for s in range(2)]
        v_cur = v_next
        for s in range(2):
            if abs(v_cur[s] - T * g) > span:
                tele_ok = False
    ok &= tele_ok
    lines.append(f"t_step_cumulative_reward_span_bound_T1_11={tele_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
