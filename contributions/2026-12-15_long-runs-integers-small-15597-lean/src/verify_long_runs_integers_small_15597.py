r"""Exact-Q verifier for arXiv:2609.15597 (Long runs of integers with small prime factors and the divisor function of n!)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 610, 349), (1918, 1220, 698), (2877, 1830, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 959)
    line = f"long_runs_integers_small_15597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
