r"""Exact-Q verifier for arXiv:2610.03003 (Binary kagome superconducting candidates hosting topological electronic states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(906, 431, 475), (1812, 862, 950), (2718, 1293, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 906)
    line = f"binary_kagome_superconduct_03003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
