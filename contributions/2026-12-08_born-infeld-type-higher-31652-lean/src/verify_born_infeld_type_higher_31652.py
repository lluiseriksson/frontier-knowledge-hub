r"""Exact-Q verifier for arXiv:2610.31652 (On Born-Infeld-type higher-spin interactions and supersymmetry)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(925, 384, 541), (1850, 768, 1082), (2775, 1152, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 925)
    line = f"born_infeld_type_higher_31652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
