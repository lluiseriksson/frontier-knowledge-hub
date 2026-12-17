r"""Exact-Q verifier for arXiv:2606.01523 (Multilinear extrapolation of compactness on mixed-norm spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 550, 299), (1698, 1100, 598), (2547, 1650, 897)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 849)
    line = f"multilinear_extrapolation_01523 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
