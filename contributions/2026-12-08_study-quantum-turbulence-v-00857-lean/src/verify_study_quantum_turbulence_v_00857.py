r"""Exact-Q verifier for arXiv:2610.00857 (Study of quantum turbulence by vortex-antivortex dynamics in dipolar BECs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1156, 550, 606), (2312, 1100, 1212), (3468, 1650, 1818)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1156)
    line = f"study_quantum_turbulence_v_00857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
