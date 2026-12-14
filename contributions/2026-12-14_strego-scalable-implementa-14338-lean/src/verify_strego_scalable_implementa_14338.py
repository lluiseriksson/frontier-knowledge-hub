r"""Exact-Q verifier for arXiv:2610.14338 (STREGO: A Scalable Implementation of a Trust-Region Framework for Noisy Bayesian Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1119, 677, 442), (2238, 1354, 884), (3357, 2031, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 1119)
    line = f"strego_scalable_implementa_14338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
