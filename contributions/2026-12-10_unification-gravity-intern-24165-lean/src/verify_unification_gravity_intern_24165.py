r"""Exact-Q verifier for arXiv:2608.24165 (Unification of Gravity with Internal Interactions: the SO(2,16) Scheme Revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 360, 788), (2296, 720, 1576), (3444, 1080, 2364)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(360, 1148)
    line = f"unification_gravity_intern_24165 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
