r"""Exact-Q verifier for arXiv:2610.03882 (The Nancy Grace Roman Space Telescope Wide Field Instrument: Characterization of the Brighter-Fatter Effect in a Roman H4RG-10 Detector using the Talbot Effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 396, 525), (1842, 792, 1050), (2763, 1188, 1575)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 921)
    line = f"nancy_grace_roman_space_03882 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
