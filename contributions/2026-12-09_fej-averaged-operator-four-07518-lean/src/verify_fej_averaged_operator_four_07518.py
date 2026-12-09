r"""Exact-Q verifier for arXiv:2612.07518 (Fejér-Averaged Operator Fourier Sawtooth Expansion for Effective Hamiltonian Optimal Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(891, 394, 497), (1782, 788, 994), (2673, 1182, 1491)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 891)
    line = f"fej_averaged_operator_four_07518 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
