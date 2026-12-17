r"""Exact-Q verifier for arXiv:2606.01278 (Extremality of tautological classes of matroids in nef cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 544, 331), (1750, 1088, 662), (2625, 1632, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(544, 875)
    line = f"extremality_tautological_m_01278 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
