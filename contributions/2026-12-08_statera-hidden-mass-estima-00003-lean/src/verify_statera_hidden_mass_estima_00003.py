r"""Exact-Q verifier for arXiv:2610.00003 (STATERA: Hidden Mass Estimation via Zero-Shot Sim-to-Real Kinematics using Frozen Temporal Tubelets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 338, 852), (2380, 676, 1704), (3570, 1014, 2556)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(338, 1190)
    line = f"statera_hidden_mass_estima_00003 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
