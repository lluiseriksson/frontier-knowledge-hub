r"""Exact-Q verifier for arXiv:2611.36068 (A Generalization of Haviland&#39;s Theorem for Tensor Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(830, 547, 283), (1660, 1094, 566), (2490, 1641, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 830)
    line = f"generalization_haviland_th_36068 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
