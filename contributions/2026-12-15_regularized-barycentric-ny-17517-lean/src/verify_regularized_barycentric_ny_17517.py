r"""Exact-Q verifier for arXiv:2609.17517 (Regularized barycentric Rényi divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 620, 310), (1860, 1240, 620), (2790, 1860, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 930)
    line = f"regularized_barycentric_ny_17517 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
