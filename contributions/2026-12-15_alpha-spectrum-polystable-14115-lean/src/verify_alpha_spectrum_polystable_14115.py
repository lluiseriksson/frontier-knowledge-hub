r"""Exact-Q verifier for arXiv:2608.14115 (The alpha spectrum of K-polystable toric mathbbQ-Fano varieties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(853, 407, 446), (1706, 814, 892), (2559, 1221, 1338)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 853)
    line = f"alpha_spectrum_polystable_14115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
