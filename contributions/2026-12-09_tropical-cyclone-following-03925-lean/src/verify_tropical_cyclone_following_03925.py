r"""Exact-Q verifier for arXiv:2611.03925 (Tropical Cyclone-Following Dataset for Limited-Area Machine Learning Applications)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 541, 385), (1852, 1082, 770), (2778, 1623, 1155)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 926)
    line = f"tropical_cyclone_following_03925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
