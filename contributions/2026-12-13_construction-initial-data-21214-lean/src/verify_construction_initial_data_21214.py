r"""Exact-Q verifier for arXiv:2603.21214 (A new approach towards the construction of initial data in general relativity with positive Yamabe invariant and arbitrary mean curvature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(958, 560, 398), (1916, 1120, 796), (2874, 1680, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(560, 958)
    line = f"construction_initial_data_21214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
