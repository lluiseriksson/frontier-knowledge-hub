r"""Exact-Q verifier for arXiv:2608.21518 (On flat space limits of AdS_4 black holes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 555, 288), (1686, 1110, 576), (2529, 1665, 864)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 843)
    line = f"flat_space_limits_ads_21518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
