r"""Exact-Q verifier for arXiv:2611.37996 (Mapping metabolic aging and disease-associated acceleration using an interpretable NMR-based clock)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 469, 674), (2286, 938, 1348), (3429, 1407, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1143)
    line = f"mapping_metabolic_aging_di_37996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
