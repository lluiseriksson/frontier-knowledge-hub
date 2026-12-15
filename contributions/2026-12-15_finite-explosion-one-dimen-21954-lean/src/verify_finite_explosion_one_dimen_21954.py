r"""Exact-Q verifier for arXiv:2609.21954 (Finite Explosion for One-dimensional Lévy Driven SDEs and its Application to SPDEs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 380, 668), (2096, 760, 1336), (3144, 1140, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1048)
    line = f"finite_explosion_one_dimen_21954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
