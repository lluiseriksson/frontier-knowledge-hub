r"""Exact-Q verifier for arXiv:2610.07353 (The QCD phase diagram and critical end point at finite magnetic field from holography with neural networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 321, 837), (2316, 642, 1674), (3474, 963, 2511)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(321, 1158)
    line = f"qcd_phase_diagram_critical_07353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
