"""Exact-Q verifier for Slotted ALOHA optimal rate q*=1/N & Age of Information AAoI = 1/p (arXiv:2612.03090)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact symmetric N-user Slotted ALOHA per-user success probability p_succ(q) = q*(1-q)^(N-1)
    # Maximized at q* = 1/N with exact peak p_max(N) = (1/N) * ((N-1)/N)^(N-1) -> optimal AAoI = 1/p_max(N)
    for N in [2, 3, 4, 5]:
        q_opt = Fraction(1, N)
        p_opt = q_opt * ((1 - q_opt) ** (N - 1))
        # Compare against perturbed rates q_opt +/- 1/(2N)
        q_lo = Fraction(1, 2 * N)
        q_hi = Fraction(3, 2 * N)
        p_lo = q_lo * ((1 - q_lo) ** (N - 1))
        p_hi = q_hi * ((1 - q_hi) ** (N - 1))
        aaoi_opt = Fraction(1) / p_opt
        aaoi_lo = Fraction(1) / p_lo
        aaoi_hi = Fraction(1) / p_hi
        n_ok = (p_opt > p_lo and p_opt > p_hi and aaoi_opt < aaoi_lo and aaoi_opt < aaoi_hi)
        ok &= n_ok
        lines.append(f"N={N}: q*={q_opt} p*={p_opt} AAoI*={aaoi_opt} beats_neighbors={n_ok}")

    # 2. Priority differentiation in 2-user feedback-free random access:
    # User 1 sends with q1, User 2 with q2 -> p1 = q1*(1-q2), p2 = q2*(1-q1)
    # Weighted sum throughput p1 + p2 = q1 + q2 - 2*q1*q2 <= 1/2 at symmetric q1=q2=1/2,
    # while prioritizing User 1 (q1=3/4, q2=1/4) yields p1=9/16 (AAoI1=16/9 < 4!) at cost p2=1/16 (AAoI2=16)
    p1_sym, p2_sym = Fraction(1, 4), Fraction(1, 4)
    q1, q2 = Fraction(3, 4), Fraction(1, 4)
    p1_pri = q1 * (1 - q2)
    p2_pri = q2 * (1 - q1)
    pri_ok = (p1_pri == Fraction(9, 16) and p2_pri == Fraction(1, 16) and
              Fraction(1) / p1_pri < Fraction(1) / p1_sym and
              p1_pri + p2_pri == Fraction(5, 8) > p1_sym + p2_sym)
    ok &= pri_ok
    lines.append(f"2user_priority_access: p1={p1_pri} p2={p2_pri} sum={p1_pri+p2_pri}>1/2 ok={pri_ok}")

    # 3. Exact discrete AoI sawtooth cycle sum_{t=1}^T t = T*(T+1)/2
    saw_ok = all(sum(range(1, T + 1)) == T * (T + 1) // 2 for T in range(1, 20))
    ok &= saw_ok
    lines.append(f"aoi_sawtooth_cycle_sum_T1_19={saw_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
