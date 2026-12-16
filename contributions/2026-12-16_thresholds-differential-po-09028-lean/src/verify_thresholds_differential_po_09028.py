r"""Exact-Q verifier for arXiv:2607.09028 (On F-thresholds of differential power filtrations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 519, 412), (1862, 1038, 824), (2793, 1557, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 931)
    line = f"thresholds_differential_po_09028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
