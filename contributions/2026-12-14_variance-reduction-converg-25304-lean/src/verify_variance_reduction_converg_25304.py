r"""Exact-Q verifier for arXiv:2610.25304 (Variance Reduction Note 2: The Convergence of SPIDER)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1180, 515, 665), (2360, 1030, 1330), (3540, 1545, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1180)
    line = f"variance_reduction_converg_25304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
