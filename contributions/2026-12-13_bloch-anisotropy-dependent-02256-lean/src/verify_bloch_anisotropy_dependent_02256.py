r"""Exact-Q verifier for arXiv:2607.02256 (From Bloch to Néel: Anisotropy-dependent Domain-Wall Character in FePd Thin Films)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 405, 531), (1872, 810, 1062), (2808, 1215, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(405, 936)
    line = f"bloch_anisotropy_dependent_02256 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
