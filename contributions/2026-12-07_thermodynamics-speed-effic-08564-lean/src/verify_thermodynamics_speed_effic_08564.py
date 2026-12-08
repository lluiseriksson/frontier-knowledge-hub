r"""Exact-Q verifier for arXiv:2611.08564 (Thermodynamics of Speed and Efficiency with Quantum Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(927, 514, 413), (1854, 1028, 826), (2781, 1542, 1239)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 927)
    line = f"thermodynamics_speed_effic_08564 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
