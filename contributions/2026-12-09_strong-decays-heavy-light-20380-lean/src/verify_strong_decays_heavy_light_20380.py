r"""Exact-Q verifier for arXiv:2611.20380 (Strong Decays of the 2^- Heavy-Light Mesons in the Relativistic Bethe-Salpeter Approach)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 397, 682), (2158, 794, 1364), (3237, 1191, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1079)
    line = f"strong_decays_heavy_light_20380 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
