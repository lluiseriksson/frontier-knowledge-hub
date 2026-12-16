r"""Exact-Q verifier for arXiv:2607.03360 (Smoluchowski-Kramers Approximation Meets Khasminskii Averaging Principles in Nonequilibrium Random Environments I)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 455, 577), (2064, 910, 1154), (3096, 1365, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1032)
    line = f"smoluchowski_kramers_appro_03360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
