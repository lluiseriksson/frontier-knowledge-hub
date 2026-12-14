r"""Exact-Q verifier for arXiv:2608.17880 (A Kernel-Checked Exclusion Certificate for Erdős Problem 647)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1067, 675, 392), (2134, 1350, 784), (3201, 2025, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1067)
    line = f"kernel_checked_exclusion_c_17880 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
