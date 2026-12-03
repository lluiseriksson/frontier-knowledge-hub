"""Exact-Q verifier for 2-topic Gaussian admixture convex-hull recovery & coalescing topic degeneracy (arXiv:2612.03267)."""
from fractions import Fraction
import hashlib

def main():
    lines = []
    ok = True

    # 1. Exact 2-topic admixture convex combination mu_d = p*theta1 + (1-p)*theta2:
    # Uniquely recovers latent mixing proportion p = (mu_d - theta2) / (theta1 - theta2) when theta1 != theta2!
    th1, th2 = Fraction(2), Fraction(7)
    rec_ok = True
    for p in [Fraction(0), Fraction(1, 5), Fraction(1, 2), Fraction(3, 4), Fraction(1)]:
        mu = p * th1 + (1 - p) * th2
        p_rec = (mu - th2) / (th1 - th2)
        if p_rec != p or not (th1 <= mu <= th2):
            rec_ok = False
    ok &= rec_ok
    lines.append(f"admixture_2topic_proportion_recovery_5pts={rec_ok}")

    # 2. Latent topic separation scaling: |mu_d(p1) - mu_d(p2)| = |p1 - p2| * |theta1 - theta2|
    # As topics coalesce (theta1 -> theta2), document mean separation vanishes linearly in |theta1 - theta2|!
    p1, p2 = Fraction(1, 4), Fraction(3, 4)
    sep_ok = True
    for gap in [Fraction(4), Fraction(1), Fraction(1, 4), Fraction(1, 16)]:
        t1, t2 = Fraction(0), gap
        m1, m2 = p1 * t1 + (1 - p1) * t2, p2 * t1 + (1 - p2) * t2
        if abs(m1 - m2) != abs(p1 - p2) * gap:
            sep_ok = False
    ok &= sep_ok
    lines.append(f"coalescing_topic_separation_scaling={sep_ok}")

    payload = "\n".join(lines)
    digest = hashlib.sha256(payload.encode()).hexdigest()[:16]
    print(payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL:", "ALL PASS" if ok else "FAIL")
    assert ok

if __name__ == "__main__":
    main()
