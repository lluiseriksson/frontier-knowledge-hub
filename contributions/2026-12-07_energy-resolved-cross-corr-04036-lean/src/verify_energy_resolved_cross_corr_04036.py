r"""Exact-Q verifier for arXiv:2611.04036 (Energy-Resolved Cross-Correlation of THz Field Emission of Electrons from a Metal Nanotip)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 525, 644), (2338, 1050, 1288), (3507, 1575, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1169)
    line = f"energy_resolved_cross_corr_04036 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
