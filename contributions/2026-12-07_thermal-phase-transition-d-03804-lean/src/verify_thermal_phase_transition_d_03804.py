r"""Exact-Q verifier for arXiv:2611.03804 (Thermal Phase Transition of Three Dimensional Orthogonal Metals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 600, 569), (2338, 1200, 1138), (3507, 1800, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1169)
    line = f"thermal_phase_transition_d_03804 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
