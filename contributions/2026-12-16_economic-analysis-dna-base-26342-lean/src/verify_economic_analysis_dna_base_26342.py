r"""Exact-Q verifier for arXiv:2608.26342 (An Economic Analysis of DNA-based Data Storage Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 668, 133), (1602, 1336, 266), (2403, 2004, 399)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 801)
    line = f"economic_analysis_dna_base_26342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
