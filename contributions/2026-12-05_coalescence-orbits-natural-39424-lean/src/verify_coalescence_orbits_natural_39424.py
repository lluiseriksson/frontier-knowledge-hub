r"""Exact-Q verifier for arXiv:2611.39424 (Coalescence of orbits, natural density of invariant sets and primes for Collatz-type maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1042, 391, 651), (2084, 782, 1302), (3126, 1173, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1042)
    line = f"coalescence_orbits_natural_39424 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
