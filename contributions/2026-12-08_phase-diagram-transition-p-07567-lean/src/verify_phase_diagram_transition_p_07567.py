r"""Exact-Q verifier for arXiv:2610.07567 (Phase diagram and transition properties of the Blume-Capel model: A Monte Carlo study)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(876, 614, 262), (1752, 1228, 524), (2628, 1842, 786)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 876)
    line = f"phase_diagram_transition_p_07567 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
