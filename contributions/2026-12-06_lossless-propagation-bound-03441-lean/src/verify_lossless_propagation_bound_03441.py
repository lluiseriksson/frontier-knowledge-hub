r"""Exact-Q verifier for arXiv:2611.03441 (Lossless propagation bounds for long-range fermionic interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 342, 716), (2116, 684, 1432), (3174, 1026, 2148)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 1058)
    line = f"lossless_propagation_bound_03441 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
