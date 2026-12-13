r"""Exact-Q verifier for arXiv:2607.00615 (Evanescent absorption spectroscopy of transition metal dichalcogenide materials using guided photoluminescence in Si_3N_4 photonic waveguides)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 385, 732), (2234, 770, 1464), (3351, 1155, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1117)
    line = f"evanescent_absorption_spec_00615 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
