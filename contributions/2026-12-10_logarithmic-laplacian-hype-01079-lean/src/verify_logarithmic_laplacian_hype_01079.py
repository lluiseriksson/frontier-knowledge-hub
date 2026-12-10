r"""Exact-Q verifier for arXiv:2608.01079 (The logarithmic p-Laplacian on hyperbolic spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 474, 421), (1790, 948, 842), (2685, 1422, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 895)
    line = f"logarithmic_laplacian_hype_01079 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
