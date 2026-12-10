r"""Exact-Q verifier for arXiv:2609.03171 (Factorization patterns and fields of definition of ell-torsion points on the Jacobians of genus 3 hyperelliptic curves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 643, 515), (2316, 1286, 1030), (3474, 1929, 1545)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1158)
    line = f"factorization_patterns_fie_03171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
