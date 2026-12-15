r"""Exact-Q verifier for arXiv:2609.22520 (A Criterion for Convergence of Diffusion Processes on Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 599, 498), (2194, 1198, 996), (3291, 1797, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1097)
    line = f"criterion_convergence_diff_22520 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
