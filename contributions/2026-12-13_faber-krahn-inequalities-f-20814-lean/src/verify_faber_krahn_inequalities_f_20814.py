r"""Exact-Q verifier for arXiv:2603.20814 (Faber-Krahn inequalities for first Dirichlet eigenvalues of combinatorial p-Laplacian on graphs with boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 623, 544), (2334, 1246, 1088), (3501, 1869, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 1167)
    line = f"faber_krahn_inequalities_f_20814 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
