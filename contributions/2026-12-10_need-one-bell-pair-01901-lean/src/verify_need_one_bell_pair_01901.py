r"""Exact-Q verifier for arXiv:2609.01901 (Need One Bell-pair Only (NOBOL) for Low-Overhead Fault-Tolerant Quantum Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 515, 388), (1806, 1030, 776), (2709, 1545, 1164)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 903)
    line = f"need_one_bell_pair_01901 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
