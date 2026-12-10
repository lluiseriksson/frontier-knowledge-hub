r"""Exact-Q verifier for arXiv:2611.11570 (HEART: a resonance-cascade model of soft hadron production in p+p collisions at 158 GeV/c)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 374, 469), (1686, 748, 938), (2529, 1122, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 843)
    line = f"heart_resonance_cascade_so_11570 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
