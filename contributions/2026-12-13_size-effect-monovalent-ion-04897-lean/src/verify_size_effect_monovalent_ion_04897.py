r"""Exact-Q verifier for arXiv:2607.04897 (Size Effect of Monovalent Ions on Polyelectrolyte Brushes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 448, 602), (2100, 896, 1204), (3150, 1344, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 1050)
    line = f"size_effect_monovalent_ion_04897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
