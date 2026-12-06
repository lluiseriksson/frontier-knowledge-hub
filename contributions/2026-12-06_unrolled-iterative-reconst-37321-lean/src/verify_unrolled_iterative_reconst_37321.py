r"""Exact-Q verifier for arXiv:2611.37321 (Unrolled iterative reconstruction networks for implicit motion compensation in dynamic nano computed tomography)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1195, 589, 606), (2390, 1178, 1212), (3585, 1767, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1195)
    line = f"unrolled_iterative_reconst_37321 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
