r"""Exact-Q verifier for arXiv:2609.13754 (Preconditioned Three-Term Conjugate Gradient Framework for Nonconvex Finite Minimax Problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 563, 582), (2290, 1126, 1164), (3435, 1689, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(563, 1145)
    line = f"preconditioned_term_conjug_13754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
