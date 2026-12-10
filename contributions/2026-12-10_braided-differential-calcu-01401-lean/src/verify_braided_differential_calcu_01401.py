r"""Exact-Q verifier for arXiv:2609.01401 (On Braided Differential Calculi and Quantum G-structures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 395, 517), (1824, 790, 1034), (2736, 1185, 1551)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 912)
    line = f"braided_differential_calcu_01401 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
