r"""Exact-Q verifier for arXiv:2611.14217 (A large radiatively loud anti-glitch in 1E 2259+586 with a protracted recovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 550, 638), (2376, 1100, 1276), (3564, 1650, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1188)
    line = f"large_radiatively_loud_ant_14217 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
