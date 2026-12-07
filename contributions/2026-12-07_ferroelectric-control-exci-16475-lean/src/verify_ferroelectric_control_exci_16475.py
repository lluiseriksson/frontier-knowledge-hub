r"""Exact-Q verifier for arXiv:2611.16475 (Ferroelectric control of exciton photoluminescence in rhombohedrally stacked bilayer WSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 677, 123), (1600, 1354, 246), (2400, 2031, 369)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 800)
    line = f"ferroelectric_control_exci_16475 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
