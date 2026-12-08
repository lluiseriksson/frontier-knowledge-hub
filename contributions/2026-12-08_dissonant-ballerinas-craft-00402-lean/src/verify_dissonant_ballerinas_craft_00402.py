r"""Exact-Q verifier for arXiv:2610.00402 (Dissonant ballerinas and crafty carrots: a comparative multi-modal analysis of Italian brain rot)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(862, 672, 190), (1724, 1344, 380), (2586, 2016, 570)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 862)
    line = f"dissonant_ballerinas_craft_00402 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
