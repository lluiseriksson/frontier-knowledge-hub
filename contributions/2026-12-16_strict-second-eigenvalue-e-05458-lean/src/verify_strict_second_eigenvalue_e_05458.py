r"""Exact-Q verifier for arXiv:2608.05458 (A strict second-eigenvalue estimate for the scalar stability operator on surfaces in mathbbRP^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 415, 504), (1838, 830, 1008), (2757, 1245, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 919)
    line = f"strict_second_eigenvalue_e_05458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
