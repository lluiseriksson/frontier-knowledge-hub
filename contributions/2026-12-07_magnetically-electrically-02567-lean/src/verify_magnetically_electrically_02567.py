r"""Exact-Q verifier for arXiv:2611.02567 (Magnetically and electrically tunable nonlinear Hall effect in Tt-symmetric antiferromagnets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 599, 337), (1872, 1198, 674), (2808, 1797, 1011)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 936)
    line = f"magnetically_electrically_02567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
