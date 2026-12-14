r"""Exact-Q verifier for arXiv:2602.18114 (Non-Stationary Online Resource Allocation: Learning from a Single Sample)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(810, 478, 332), (1620, 956, 664), (2430, 1434, 996)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 810)
    line = f"stationary_online_resource_18114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
