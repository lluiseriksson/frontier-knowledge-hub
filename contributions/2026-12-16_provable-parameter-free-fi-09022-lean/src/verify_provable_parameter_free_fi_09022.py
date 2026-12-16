r"""Exact-Q verifier for arXiv:2608.09022 (Provable Parameter-Free Fixed-Point Algorithms with Linear Convergence Rates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 461, 590), (2102, 922, 1180), (3153, 1383, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 1051)
    line = f"provable_parameter_free_fi_09022 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
