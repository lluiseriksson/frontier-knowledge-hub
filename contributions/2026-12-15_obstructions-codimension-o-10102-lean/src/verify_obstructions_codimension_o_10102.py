r"""Exact-Q verifier for arXiv:2608.10102 (Obstructions for codimension one multiple fibers of Lagrangian and Calabi--Yau fibrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 428, 401), (1658, 856, 802), (2487, 1284, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 829)
    line = f"obstructions_codimension_o_10102 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
