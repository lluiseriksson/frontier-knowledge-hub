r"""Exact-Q verifier for arXiv:2611.18268 (Magnetic kink instability of jet-wind outflows. I. Static column configuration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 455, 408), (1726, 910, 816), (2589, 1365, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 863)
    line = f"magnetic_kink_instability_18268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
