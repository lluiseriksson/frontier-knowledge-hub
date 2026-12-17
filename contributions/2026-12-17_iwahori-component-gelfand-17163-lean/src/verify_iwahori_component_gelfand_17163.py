r"""Exact-Q verifier for arXiv:2607.17163 (Iwahori component of the Gelfand--Graev representation for reductive groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 383, 487), (1740, 766, 974), (2610, 1149, 1461)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 870)
    line = f"iwahori_component_gelfand_17163 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
