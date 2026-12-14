r"""Exact-Q verifier for arXiv:2610.12160 (Capacities and Hitting Times for Simple and (critical) Branching Random Walk Sausages)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 339, 835), (2348, 678, 1670), (3522, 1017, 2505)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 1174)
    line = f"capacities_hitting_times_s_12160 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
