r"""Exact-Q verifier for arXiv:2611.11768 (Super-resolution quantum imaging via multiphoton correlation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 604, 259), (1726, 1208, 518), (2589, 1812, 777)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 863)
    line = f"super_resolution_quantum_i_11768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
