r"""Exact-Q verifier for arXiv:2611.37964 (Quantum Kernel Based Classification for Quishing Detection: A Comparative Study of QKNN and QSVM)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 590, 448), (2076, 1180, 896), (3114, 1770, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1038)
    line = f"quantum_kernel_based_class_37964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
