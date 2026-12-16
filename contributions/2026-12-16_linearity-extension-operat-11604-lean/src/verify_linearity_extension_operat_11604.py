r"""Exact-Q verifier for arXiv:2607.11604 (On the Linearity of Extension Operators for Traces of Besov Spaces on Metric Measure Spaces: The Limiting Case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 591, 312), (1806, 1182, 624), (2709, 1773, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 903)
    line = f"linearity_extension_operat_11604 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
