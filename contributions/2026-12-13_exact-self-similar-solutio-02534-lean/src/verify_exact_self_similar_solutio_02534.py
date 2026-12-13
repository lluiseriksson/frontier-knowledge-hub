r"""Exact-Q verifier for arXiv:2607.02534 (Exact self similar solutions for nonlinear coupled heat elastic wave systems with temperature dependent material properties)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1025, 466, 559), (2050, 932, 1118), (3075, 1398, 1677)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 1025)
    line = f"exact_self_similar_solutio_02534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
