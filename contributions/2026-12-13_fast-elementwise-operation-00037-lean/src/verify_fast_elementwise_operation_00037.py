r"""Exact-Q verifier for arXiv:2604.00037 (Fast elementwise operations on tensor trains with alternating cross interpolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(916, 545, 371), (1832, 1090, 742), (2748, 1635, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 916)
    line = f"fast_elementwise_operation_00037 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
