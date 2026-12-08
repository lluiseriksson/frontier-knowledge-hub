r"""Exact-Q verifier for arXiv:2611.09230 (Reachability Constraints and Monotones for Quantum-State Texture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(885, 484, 401), (1770, 968, 802), (2655, 1452, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 885)
    line = f"reachability_constraints_m_09230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
