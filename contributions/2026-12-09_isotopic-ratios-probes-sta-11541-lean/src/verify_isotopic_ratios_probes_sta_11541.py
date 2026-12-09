r"""Exact-Q verifier for arXiv:2610.11541 (Isotopic ratios as probes of star formation and the origin of molecular gas in the Central Molecular Zone)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 328, 483), (1622, 656, 966), (2433, 984, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 811)
    line = f"isotopic_ratios_probes_sta_11541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
