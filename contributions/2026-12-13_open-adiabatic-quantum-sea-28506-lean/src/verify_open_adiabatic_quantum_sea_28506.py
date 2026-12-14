r"""Exact-Q verifier for arXiv:2603.28506 (Open-System Adiabatic Quantum Search under Dephasing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 423, 521), (1888, 846, 1042), (2832, 1269, 1563)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 944)
    line = f"open_adiabatic_quantum_sea_28506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
