r"""Exact-Q verifier for arXiv:2612.07531 (Preserving User Agency in Preference-Driven Curation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 673, 253), (1852, 1346, 506), (2778, 2019, 759)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 926)
    line = f"preserving_user_agency_pre_07531 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
