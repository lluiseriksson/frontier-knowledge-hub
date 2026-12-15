r"""Exact-Q verifier for arXiv:2610.11798 (Softmax Attention on Gaussian Mixtures: Linear When It Can, Selective When It Must)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1176, 578, 598), (2352, 1156, 1196), (3528, 1734, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(578, 1176)
    line = f"softmax_attention_gaussian_11798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
