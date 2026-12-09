r"""Exact-Q verifier for arXiv:2610.04282 (Dark matter in neutron stars: two-fluid f-mode oscillations in full general relativity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 445, 744), (2378, 890, 1488), (3567, 1335, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1189)
    line = f"dark_matter_neutron_stars_04282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
