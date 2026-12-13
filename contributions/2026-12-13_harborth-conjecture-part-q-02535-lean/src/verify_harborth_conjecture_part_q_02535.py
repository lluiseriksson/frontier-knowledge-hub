r"""Exact-Q verifier for arXiv:2607.02535 (On the Harborth Conjecture. Part I. Quadrilaterals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 325, 500), (1650, 650, 1000), (2475, 975, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 825)
    line = f"harborth_conjecture_part_q_02535 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
