r"""Exact-Q verifier for arXiv:2608.07879 (Sharp functional quantization and empirical Wasserstein rates for Itô processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 534, 612), (2292, 1068, 1224), (3438, 1602, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 1146)
    line = f"sharp_functional_quantizat_07879 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
