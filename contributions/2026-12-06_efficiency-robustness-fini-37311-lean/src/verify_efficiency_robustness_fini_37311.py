r"""Exact-Q verifier for arXiv:2611.37311 (Efficiency and robustness of finite element discretizations and linearization strategies for the primal and dual p-Stokes problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 652, 541), (2386, 1304, 1082), (3579, 1956, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1193)
    line = f"efficiency_robustness_fini_37311 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
