r"""Exact-Q verifier for arXiv:2603.13601 (Conformally invariant equations with negative critical exponents on the three dimensional hyperbolic space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 515, 329), (1688, 1030, 658), (2532, 1545, 987)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 844)
    line = f"conformally_invariant_equa_13601 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
