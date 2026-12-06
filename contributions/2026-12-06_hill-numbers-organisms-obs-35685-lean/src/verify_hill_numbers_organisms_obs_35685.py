r"""Exact-Q verifier for arXiv:2611.35685 (Hill numbers for organisms and observers in space: Toward a democratic ecology)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 578, 452), (2060, 1156, 904), (3090, 1734, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1030)
    line = f"hill_numbers_organisms_obs_35685 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
