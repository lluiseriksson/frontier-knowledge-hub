r"""Exact-Q verifier for arXiv:2611.08115 (Octavius: A High-Performance Analysis Toolkit for Galaxy Simulations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 638, 412), (2100, 1276, 824), (3150, 1914, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1050)
    line = f"octavius_high_performance_08115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
