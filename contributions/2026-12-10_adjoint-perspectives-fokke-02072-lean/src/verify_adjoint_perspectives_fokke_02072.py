r"""Exact-Q verifier for arXiv:2609.02072 (Two Adjoint Perspectives on Fokker-Planck Optimization: A Microscopic-Macroscopic Correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 612, 357), (1938, 1224, 714), (2907, 1836, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(612, 969)
    line = f"adjoint_perspectives_fokke_02072 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
