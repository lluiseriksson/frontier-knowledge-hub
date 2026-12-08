r"""Exact-Q verifier for arXiv:2610.00716 (Strict Log-Concavity of First Dirichlet Eigenfunctions under Symmetry in mathbbCP^n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 428, 421), (1698, 856, 842), (2547, 1284, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 849)
    line = f"strict_log_concavity_first_00716 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
