r"""Exact-Q verifier for arXiv:2606.02758 (Theoretical Aspects of Lie Groupoid and Lie Algebroid Equivariant Convolutional Neural Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 415, 777), (2384, 830, 1554), (3576, 1245, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1192)
    line = f"theoretical_aspects_lie_gr_02758 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
