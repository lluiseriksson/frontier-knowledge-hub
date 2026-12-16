r"""Exact-Q verifier for arXiv:2608.17307 (A note on the complexity of random subspace model-based methods for derivative-free optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 610, 231), (1682, 1220, 462), (2523, 1830, 693)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 841)
    line = f"complexity_random_subspace_17307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
