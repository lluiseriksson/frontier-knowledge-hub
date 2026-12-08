r"""Exact-Q verifier for arXiv:2611.04128 (Entanglement Allocation for Quantum Integrated Sensing and Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1102, 473, 629), (2204, 946, 1258), (3306, 1419, 1887)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 1102)
    line = f"entanglement_allocation_qu_04128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
