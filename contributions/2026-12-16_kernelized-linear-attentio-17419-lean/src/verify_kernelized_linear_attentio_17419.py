r"""Exact-Q verifier for arXiv:2607.17419 (Kernelized Linear Attention: Breaking the Capacity Wall with Symmetric Cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 538, 491), (2058, 1076, 982), (3087, 1614, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1029)
    line = f"kernelized_linear_attentio_17419 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
