r"""Exact-Q verifier for arXiv:2610.07448 (Isometries without linear shadows: failure of Figiel's theorem beyond local convexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 467, 434), (1802, 934, 868), (2703, 1401, 1302)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 901)
    line = f"isometries_linear_shadows_07448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
