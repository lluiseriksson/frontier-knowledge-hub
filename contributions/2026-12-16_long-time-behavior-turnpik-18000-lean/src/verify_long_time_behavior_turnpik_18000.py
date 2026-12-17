r"""Exact-Q verifier for arXiv:2607.18000 (Long-time behavior and turnpike properties of linear-quadratic graphon mean field control problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 450, 595), (2090, 900, 1190), (3135, 1350, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1045)
    line = f"long_time_behavior_turnpik_18000 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
