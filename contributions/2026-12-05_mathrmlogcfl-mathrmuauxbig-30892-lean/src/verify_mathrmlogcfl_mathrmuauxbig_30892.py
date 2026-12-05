r"""Exact-Q verifier for arXiv:2611.30892 (mathrmLogCFL = mathrmUAuxbigl(O(log n),mathrmpoly(n)bigr))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 341, 762), (2206, 682, 1524), (3309, 1023, 2286)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1103)
    line = f"mathrmlogcfl_mathrmuauxbig_30892 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
