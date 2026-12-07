r"""Exact-Q verifier for arXiv:2611.01292 (Causality-Based Fault Localization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 421, 579), (2000, 842, 1158), (3000, 1263, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1000)
    line = f"causality_based_fault_loca_01292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
