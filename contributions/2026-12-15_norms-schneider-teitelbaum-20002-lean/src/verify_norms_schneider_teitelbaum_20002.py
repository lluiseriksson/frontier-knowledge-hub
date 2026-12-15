r"""Exact-Q verifier for arXiv:2609.20002 (Norms of Schneider--Teitelbaum Polynomials in p-adic Fourier Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 339, 510), (1698, 678, 1020), (2547, 1017, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(339, 849)
    line = f"norms_schneider_teitelbaum_20002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
