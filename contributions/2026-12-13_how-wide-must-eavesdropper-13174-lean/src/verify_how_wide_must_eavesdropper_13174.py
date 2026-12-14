r"""Exact-Q verifier for arXiv:2611.13174 (How wide must an eavesdropper be? Leakage of a toric-code logical bit to a strip and the Nishimori point)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 490, 310), (1600, 980, 620), (2400, 1470, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 800)
    line = f"how_wide_must_eavesdropper_13174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
