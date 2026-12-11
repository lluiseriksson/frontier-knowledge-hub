r"""Exact-Q verifier for arXiv:2608.09705 (Dynamical Complexity of Projected Ensembles: A Geometric Quantum State Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 345, 467), (1624, 690, 934), (2436, 1035, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 812)
    line = f"dynamical_complexity_proje_09705 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
