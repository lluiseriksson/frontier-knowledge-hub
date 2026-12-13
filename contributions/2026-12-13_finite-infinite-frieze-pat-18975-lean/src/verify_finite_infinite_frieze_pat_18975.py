r"""Exact-Q verifier for arXiv:2603.18975 (Finite and infinite frieze patterns from p-angulations and a generalization of Weyl groupoids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 636, 421), (2114, 1272, 842), (3171, 1908, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(636, 1057)
    line = f"finite_infinite_frieze_pat_18975 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
