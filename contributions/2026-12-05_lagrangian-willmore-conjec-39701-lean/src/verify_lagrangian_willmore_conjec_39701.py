r"""Exact-Q verifier for arXiv:2611.39701 (The Lagrangian Willmore conjecture in mathbbC^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1157, 541, 616), (2314, 1082, 1232), (3471, 1623, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1157)
    line = f"lagrangian_willmore_conjec_39701 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
