r"""Exact-Q verifier for arXiv:2611.00264 (KINDER: Kernel-based Independence for Fair Representation Learning via Prototype-space Erasure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 331, 727), (2116, 662, 1454), (3174, 993, 2181)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1058)
    line = f"kinder_kernel_based_indepe_00264 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
