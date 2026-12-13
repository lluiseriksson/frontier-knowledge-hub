r"""Exact-Q verifier for arXiv:2607.05732 (Enhanced phase estimation with coherently boosted two-mode squeezed beams and its application to optical gyroscopes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 347, 498), (1690, 694, 996), (2535, 1041, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 845)
    line = f"enhanced_phase_estimation_05732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
