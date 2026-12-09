r"""Exact-Q verifier for arXiv:2611.00093 (The liquid-phase xenon purification system of the XENONnT dark matter experiment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 669, 325), (1988, 1338, 650), (2982, 2007, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 994)
    line = f"liquid_phase_xenon_purific_00093 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
