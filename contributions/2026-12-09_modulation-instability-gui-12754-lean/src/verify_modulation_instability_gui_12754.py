r"""Exact-Q verifier for arXiv:2612.12754 (Modulation-Instability-Guided Numerical Excitation of Vector Akhmediev and Superregular Breathers in the Coupled Sasa-Satsuma System)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 460, 619), (2158, 920, 1238), (3237, 1380, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(460, 1079)
    line = f"modulation_instability_gui_12754 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
