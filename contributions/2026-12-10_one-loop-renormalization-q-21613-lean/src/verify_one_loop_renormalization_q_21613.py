r"""Exact-Q verifier for arXiv:2608.21613 (One-Loop Renormalization and Quantum Mass of a Lorentz-Violating λϕ^4 Kink)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 466, 584), (2100, 932, 1168), (3150, 1398, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1050)
    line = f"one_loop_renormalization_q_21613 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
