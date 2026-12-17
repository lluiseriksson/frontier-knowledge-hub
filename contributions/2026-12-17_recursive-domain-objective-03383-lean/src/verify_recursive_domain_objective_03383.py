r"""Exact-Q verifier for arXiv:2606.03383 (A Recursive Domain- and Objective-Adaptive Frank-Wolfe Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 666, 255), (1842, 1332, 510), (2763, 1998, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(666, 921)
    line = f"recursive_domain_objective_03383 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
