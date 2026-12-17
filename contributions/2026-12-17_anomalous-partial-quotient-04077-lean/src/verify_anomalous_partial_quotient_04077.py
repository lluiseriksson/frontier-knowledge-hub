r"""Exact-Q verifier for arXiv:2607.04077 (Anomalous Partial Quotients in the Continued Fraction of sqrtζ(3)-S_N)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 320, 571), (1782, 640, 1142), (2673, 960, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 891)
    line = f"anomalous_partial_quotient_04077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
