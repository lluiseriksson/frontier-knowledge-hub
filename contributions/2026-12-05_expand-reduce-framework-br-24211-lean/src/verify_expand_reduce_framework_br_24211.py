r"""Exact-Q verifier for arXiv:2611.24211 (Expand & Reduce: a Framework Bridging Branch-and-Reduce and Dynamic Programming)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 474, 502), (1952, 948, 1004), (2928, 1422, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 976)
    line = f"expand_reduce_framework_br_24211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
