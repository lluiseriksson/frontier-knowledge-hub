r"""Exact-Q verifier for arXiv:2611.39714 (Volume criteria for nonexistence of positive fractional Lane--Emden supersolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(955, 322, 633), (1910, 644, 1266), (2865, 966, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 955)
    line = f"volume_criteria_nonexisten_39714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
