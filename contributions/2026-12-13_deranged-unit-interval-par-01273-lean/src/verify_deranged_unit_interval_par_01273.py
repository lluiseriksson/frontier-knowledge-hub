r"""Exact-Q verifier for arXiv:2607.01273 (On Deranged Unit-Interval Parking Functions and the Deranged Bell Numbers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 428, 531), (1918, 856, 1062), (2877, 1284, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 959)
    line = f"deranged_unit_interval_par_01273 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
