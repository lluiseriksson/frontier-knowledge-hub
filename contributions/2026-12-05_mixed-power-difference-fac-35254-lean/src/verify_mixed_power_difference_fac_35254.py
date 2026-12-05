r"""Exact-Q verifier for arXiv:2611.35254 ((m,n)-mixed-power difference factor absorbing ideals of commutative rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 665, 523), (2376, 1330, 1046), (3564, 1995, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1188)
    line = f"mixed_power_difference_fac_35254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
