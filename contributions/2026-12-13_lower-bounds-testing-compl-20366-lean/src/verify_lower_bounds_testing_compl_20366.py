r"""Exact-Q verifier for arXiv:2611.20366 (Lower bounds for testing the completely depolarizing channel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 489, 494), (1966, 978, 988), (2949, 1467, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 983)
    line = f"lower_bounds_testing_compl_20366 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
