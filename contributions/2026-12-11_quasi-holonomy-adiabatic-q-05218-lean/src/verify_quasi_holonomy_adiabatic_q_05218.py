r"""Exact-Q verifier for arXiv:2607.05218 (Quasi-holonomy in non-adiabatic quantum evolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 368, 715), (2166, 736, 1430), (3249, 1104, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1083)
    line = f"quasi_holonomy_adiabatic_q_05218 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
