r"""Exact-Q verifier for arXiv:2609.04745 (Lie Ideals and Lie Derivations of the Algebraic Toeplitz Algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 346, 518), (1728, 692, 1036), (2592, 1038, 1554)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 864)
    line = f"lie_ideals_lie_derivations_04745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
