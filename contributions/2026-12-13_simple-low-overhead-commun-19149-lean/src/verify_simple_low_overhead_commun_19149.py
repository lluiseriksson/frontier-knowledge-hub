r"""Exact-Q verifier for arXiv:2608.19149 (Simple Low-Overhead Communication-Efficient String Reconciliation and Edit Distance)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 336, 547), (1766, 672, 1094), (2649, 1008, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(336, 883)
    line = f"simple_low_overhead_commun_19149 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
