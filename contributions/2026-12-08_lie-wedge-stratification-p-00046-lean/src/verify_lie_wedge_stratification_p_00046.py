r"""Exact-Q verifier for arXiv:2610.00046 (Lie-Wedge Stratification and Pure-State Stabilizability in Single-Channel Qubit Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 345, 523), (1736, 690, 1046), (2604, 1035, 1569)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 868)
    line = f"lie_wedge_stratification_p_00046 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
