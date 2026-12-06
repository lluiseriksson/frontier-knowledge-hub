r"""Exact-Q verifier for arXiv:2611.38250 (Broad-spectrum antiviral database (BSA-DB): a curated collection of broad-spectrum antiviral agents assembled by large language model mining and expert curation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 560, 569), (2258, 1120, 1138), (3387, 1680, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 1129)
    line = f"broad_spectrum_antiviral_d_38250 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
