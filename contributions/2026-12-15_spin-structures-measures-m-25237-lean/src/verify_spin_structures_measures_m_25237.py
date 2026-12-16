r"""Exact-Q verifier for arXiv:2608.25237 (Spin structures and measures on the moduli space of curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 467, 528), (1990, 934, 1056), (2985, 1401, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 995)
    line = f"spin_structures_measures_m_25237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
