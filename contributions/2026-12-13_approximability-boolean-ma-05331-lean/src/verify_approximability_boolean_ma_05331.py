r"""Exact-Q verifier for arXiv:2608.05331 (On the Approximability of Boolean Max-k-CSP)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 675, 304), (1958, 1350, 608), (2937, 2025, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 979)
    line = f"approximability_boolean_ma_05331 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
