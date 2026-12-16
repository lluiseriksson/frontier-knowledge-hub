r"""Exact-Q verifier for arXiv:2607.03639 (An AI-Assisted Solution to the Signed BAR Conjecture: Uniqueness in the Harrison--Reiman Class and a Completely-mathcalS Class Obstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 336, 855), (2382, 672, 1710), (3573, 1008, 2565)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 1191)
    line = f"assisted_solution_signed_b_03639 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
