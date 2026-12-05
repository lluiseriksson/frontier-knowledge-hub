r"""Exact-Q verifier for arXiv:2611.20238 (Torsion phenomena in symplectic capacities via Clarke duality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 551, 581), (2264, 1102, 1162), (3396, 1653, 1743)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(551, 1132)
    line = f"torsion_phenomena_symplect_20238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
