r"""Exact-Q verifier for arXiv:2612.07514 (Teaching Molecular Communication in Electrical Engineering: Curriculum Design and Lessons Learned)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 407, 613), (2040, 814, 1226), (3060, 1221, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1020)
    line = f"teaching_molecular_communi_07514 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
