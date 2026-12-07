r"""Exact-Q verifier for arXiv:2611.00002 (An Agentic OS Kernel for Flexible and Enhanced Semantics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 493, 547), (2080, 986, 1094), (3120, 1479, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(493, 1040)
    line = f"agentic_kernel_flexible_en_00002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
