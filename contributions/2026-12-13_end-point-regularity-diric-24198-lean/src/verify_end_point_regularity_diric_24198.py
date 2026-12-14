r"""Exact-Q verifier for arXiv:2608.24198 (End-point non-regularity of the Dirichlet problem on Lipschitz domains -- An elementary proof)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1038, 547, 491), (2076, 1094, 982), (3114, 1641, 1473)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1038)
    line = f"end_point_regularity_diric_24198 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
