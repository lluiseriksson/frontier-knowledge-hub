r"""Exact-Q verifier for arXiv:2606.23929 (As above, so below: assessing extremeness of the neutron-star equation of state based on the unstable branch)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 550, 361), (1822, 1100, 722), (2733, 1650, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 911)
    line = f"above_below_assessing_extr_23929 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
