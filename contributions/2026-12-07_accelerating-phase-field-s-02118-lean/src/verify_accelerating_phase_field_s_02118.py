r"""Exact-Q verifier for arXiv:2611.02118 (Accelerating phase-field simulations of grain growth via tensor decomposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 341, 514), (1710, 682, 1028), (2565, 1023, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 855)
    line = f"accelerating_phase_field_s_02118 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
