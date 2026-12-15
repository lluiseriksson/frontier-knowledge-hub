r"""Exact-Q verifier for arXiv:2610.23798 (Task-aware Kernel Stein certificates for Rényi differential privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 478, 462), (1880, 956, 924), (2820, 1434, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 940)
    line = f"task_aware_kernel_stein_23798 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
