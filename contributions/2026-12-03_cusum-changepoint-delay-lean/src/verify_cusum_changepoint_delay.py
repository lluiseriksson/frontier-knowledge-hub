"""Exact-Q verifier for Page's CUSUM recursion non-negativity & post-change linear drift detection delay (arXiv:2612.02773)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact Page CUSUM recursion W_{t+1} = max(0, W_t + z_t)
    # Pre-change negative drift z_t = -1/2 keeps W_t = 0; post-change positive drift z_t >= delta = 3/4
    # drives W_t >= (t - tau)*delta -> guaranteed threshold crossing at h = 3 within ceil(3 / (3/4)) = 4 steps!
    z_seq = [Fraction(-1, 2), Fraction(-1, 4), Fraction(1, 4), Fraction(-1, 2),  # pre-change (tau = 4)
             Fraction(3, 4), Fraction(1), Fraction(3, 4), Fraction(5, 4)]        # post-change (delta = 3/4)
    W = [Fraction(0)]
    for z in z_seq:
        W.append(max(Fraction(0), W[-1] + z))

    nonneg_ok = all(w >= 0 for w in W)
    # After tau = 4, W[4 + k] >= k * (3/4) for k = 0..4, crossing h = 3 at or before step 4 + 4 = 8!
    delta = Fraction(3, 4)
    drift_ok = all(W[4 + k] >= k * delta for k in range(5))
    h = Fraction(3)
    cross_step = next(t for t, w in enumerate(W) if w >= h)
    delay = cross_step - 4
    delay_ok = (delay <= 4 and W[cross_step] >= h)
    ok &= (nonneg_ok and drift_ok and delay_ok)
    lines.append(f"cusum_trajectory={[str(w) for w in W]} nonneg={nonneg_ok} drift_lb={drift_ok} delay={delay}<=4 ok={delay_ok}")

    # 2. Exact CUSUM max-suffix equivalence: W_n == max_{0 <= k <= n} sum_{j=k+1}^n z_j
    suff_ok = True
    for n in range(len(W)):
        max_suff = max(sum(z_seq[k:n], Fraction(0)) for k in range(n + 1))
        if W[n] != max_suff:
            suff_ok = False
    ok &= suff_ok
    lines.append(f"cusum_max_suffix_equivalence_all_steps={suff_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
