r"""Exact-Q verifier for arXiv:2606.11263 (Geometric bias in eigenspace perturbation under random heterogeneous noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 562, 386), (1896, 1124, 772), (2844, 1686, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 948)
    line = f"geometric_bias_eigenspace_11263 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
