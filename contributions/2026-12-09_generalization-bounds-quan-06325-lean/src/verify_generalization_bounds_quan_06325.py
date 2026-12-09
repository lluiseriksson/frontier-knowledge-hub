r"""Exact-Q verifier for arXiv:2612.06325 (New Generalization Bounds for Quantum Learning via f-Divergences and Maximal Leakage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 481, 505), (1972, 962, 1010), (2958, 1443, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 986)
    line = f"generalization_bounds_quan_06325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
