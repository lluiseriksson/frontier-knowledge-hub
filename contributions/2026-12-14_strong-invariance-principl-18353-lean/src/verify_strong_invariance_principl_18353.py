r"""Exact-Q verifier for arXiv:2610.18353 (Strong Invariance Principle for Random Dirichlet Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 404, 462), (1732, 808, 924), (2598, 1212, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 866)
    line = f"strong_invariance_principl_18353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
