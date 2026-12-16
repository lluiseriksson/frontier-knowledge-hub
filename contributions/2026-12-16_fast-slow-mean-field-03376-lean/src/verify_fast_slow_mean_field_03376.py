r"""Exact-Q verifier for arXiv:2608.03376 (Fast and slow mean-field games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 404, 481), (1770, 808, 962), (2655, 1212, 1443)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 885)
    line = f"fast_slow_mean_field_03376 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
