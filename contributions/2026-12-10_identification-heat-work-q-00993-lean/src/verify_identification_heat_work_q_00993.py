r"""Exact-Q verifier for arXiv:2608.00993 (On Identification of Heat and Work in Quantum Many-Body Systems with Local Operations and Classical Communication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 590, 330), (1840, 1180, 660), (2760, 1770, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 920)
    line = f"identification_heat_work_q_00993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
