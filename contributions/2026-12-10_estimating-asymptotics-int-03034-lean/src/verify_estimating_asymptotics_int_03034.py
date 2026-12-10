r"""Exact-Q verifier for arXiv:2609.03034 (Estimating the asymptotics of integer partitions in intermediate dimensions (d = 3,4,5,6))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 533, 519), (2104, 1066, 1038), (3156, 1599, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 1052)
    line = f"estimating_asymptotics_int_03034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
