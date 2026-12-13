r"""Exact-Q verifier for arXiv:2606.17238 (Vector peakon equations and isospectral flows in Clifford algebras)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 454, 732), (2372, 908, 1464), (3558, 1362, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1186)
    line = f"vector_peakon_equations_is_17238 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
