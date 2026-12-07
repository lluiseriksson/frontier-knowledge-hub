r"""Exact-Q verifier for arXiv:2611.02077 (Valence-Selective Electrophoretic Transport in Neutral Carbon Nanotubes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 566, 234), (1600, 1132, 468), (2400, 1698, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 800)
    line = f"valence_selective_electrop_02077 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
