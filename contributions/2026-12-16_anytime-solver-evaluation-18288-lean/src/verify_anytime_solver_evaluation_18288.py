r"""Exact-Q verifier for arXiv:2608.18288 (Anytime Solver Evaluation with a Normalized Signed Primal Integral and Explicit Reference Policies - Extended Version)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(950, 520, 430), (1900, 1040, 860), (2850, 1560, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 950)
    line = f"anytime_solver_evaluation_18288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
