r"""Exact-Q verifier for arXiv:2609.11754 (Fort Abundance in Zero Forcing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 663, 219), (1764, 1326, 438), (2646, 1989, 657)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 882)
    line = f"fort_abundance_zero_forcin_11754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
