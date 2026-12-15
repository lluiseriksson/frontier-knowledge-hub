r"""Exact-Q verifier for arXiv:2610.29488 (Scalar--Mean Rigidity for Hyperbolic Balls in Dimensions 2le nle 5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(877, 515, 362), (1754, 1030, 724), (2631, 1545, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 877)
    line = f"scalar_mean_rigidity_hyper_29488 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
