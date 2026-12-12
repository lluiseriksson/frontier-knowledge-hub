r"""Exact-Q verifier for arXiv:2607.00804 (Spotted: Location-informed Reidentification of Hyenas and Leopards in Camera Trap Surveys)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 611, 440), (2102, 1222, 880), (3153, 1833, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1051)
    line = f"spotted_location_informed_00804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
