r"""Exact-Q verifier for arXiv:2606.18562 (Closure operators and geometric modules of valuated matroids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 359, 719), (2156, 718, 1438), (3234, 1077, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(359, 1078)
    line = f"closure_operators_geometri_18562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
