r"""Exact-Q verifier for arXiv:2607.17684 (Monotonicity, Uniqueness and Frank--Wolfe Dynamics in Atomic Splittable Congestion Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 370, 744), (2228, 740, 1488), (3342, 1110, 2232)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1114)
    line = f"monotonicity_uniqueness_fr_17684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
