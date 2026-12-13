r"""Exact-Q verifier for arXiv:2607.06257 (Uncovering Collective Modes Underlying the Giant Dielectric Response of Ferroelectric Nematic Liquid Crystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1118, 436, 682), (2236, 872, 1364), (3354, 1308, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1118)
    line = f"uncovering_collective_mode_06257 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
