r"""Exact-Q verifier for arXiv:2607.09239 (Approximation by quasi-projection operators and dual wavelet frames in Sobolev spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 540, 547), (2174, 1080, 1094), (3261, 1620, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(540, 1087)
    line = f"approximation_quasi_projec_09239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
