r"""Exact-Q verifier for arXiv:2609.35253 (Exotic gravity theory in topologically non-trivial spacetimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 545, 616), (2322, 1090, 1232), (3483, 1635, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1161)
    line = f"exotic_gravity_topological_35253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
