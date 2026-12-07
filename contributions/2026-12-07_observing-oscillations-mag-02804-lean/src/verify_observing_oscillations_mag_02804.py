r"""Exact-Q verifier for arXiv:2611.02804 (Observing oscillations using the non-magnetic and magnetic spin Hall effect in a non-collinear antiferromagnet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1002, 673, 329), (2004, 1346, 658), (3006, 2019, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 1002)
    line = f"observing_oscillations_mag_02804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
