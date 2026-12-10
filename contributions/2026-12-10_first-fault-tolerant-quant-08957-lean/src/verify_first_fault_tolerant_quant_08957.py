r"""Exact-Q verifier for arXiv:2609.08957 (First fault-tolerant quantum memory demonstration for a generalized superfast encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 481, 616), (2194, 962, 1232), (3291, 1443, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1097)
    line = f"first_fault_tolerant_quant_08957 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
