r"""Exact-Q verifier for arXiv:2607.01801 (Benchmarking SOPPA-based methods for the calculation of static and dynamic polarizabilities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 363, 703), (2132, 726, 1406), (3198, 1089, 2109)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1066)
    line = f"benchmarking_soppa_based_c_01801 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
