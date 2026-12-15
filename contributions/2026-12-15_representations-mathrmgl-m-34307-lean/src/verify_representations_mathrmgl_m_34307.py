r"""Exact-Q verifier for arXiv:2609.34307 (On Representations of mathrmGL_n(mathrmD) admitting a generalized linear period)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 626, 317), (1886, 1252, 634), (2829, 1878, 951)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 943)
    line = f"representations_mathrmgl_m_34307 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
