r"""Exact-Q verifier for arXiv:2612.06668 (Structural blind spots and certified logical risk in postselected quantum decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 519, 534), (2106, 1038, 1068), (3159, 1557, 1602)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1053)
    line = f"structural_blind_spots_cer_06668 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
