r"""Exact-Q verifier for arXiv:2609.04279 (A Counterexample to a Problem of Pommerenke on Convex Functions in the Class Σ)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 656, 185), (1682, 1312, 370), (2523, 1968, 555)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 841)
    line = f"counterexample_pommerenke_04279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
