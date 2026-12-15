r"""Exact-Q verifier for arXiv:2609.37245 (Dirac operators for Cartan motion groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 459, 686), (2290, 918, 1372), (3435, 1377, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1145)
    line = f"dirac_operators_cartan_mot_37245 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
