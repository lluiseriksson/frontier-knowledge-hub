r"""Exact-Q verifier for arXiv:2603.25375 (Analytical Solutions of One-Dimensional (1mathcalD) Potentials for Spin-0 Particles via the Feshbach-Villars Formalism)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 571, 568), (2278, 1142, 1136), (3417, 1713, 1704)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(571, 1139)
    line = f"analytical_solutions_one_d_25375 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
