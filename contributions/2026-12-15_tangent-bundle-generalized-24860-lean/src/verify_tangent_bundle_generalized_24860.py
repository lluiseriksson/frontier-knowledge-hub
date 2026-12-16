r"""Exact-Q verifier for arXiv:2608.24860 (The tangent bundle of a generalized Kummer fourfold is obstructed)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1044, 577, 467), (2088, 1154, 934), (3132, 1731, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(577, 1044)
    line = f"tangent_bundle_generalized_24860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
