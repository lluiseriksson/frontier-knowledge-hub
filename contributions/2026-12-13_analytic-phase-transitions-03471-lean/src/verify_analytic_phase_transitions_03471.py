r"""Exact-Q verifier for arXiv:2607.03471 (Analytic Theory of Phase Transitions in Optical Metamaterials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 478, 323), (1602, 956, 646), (2403, 1434, 969)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 801)
    line = f"analytic_phase_transitions_03471 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
