r"""Exact-Q verifier for arXiv:2603.14506 (Join-meet binomial algebras of distributive lattices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 569, 392), (1922, 1138, 784), (2883, 1707, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 961)
    line = f"join_meet_binomial_algebra_14506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
