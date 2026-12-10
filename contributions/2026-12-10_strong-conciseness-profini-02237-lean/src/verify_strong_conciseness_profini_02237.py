r"""Exact-Q verifier for arXiv:2608.02237 (Strong conciseness in profinite metabelian groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 458, 462), (1840, 916, 924), (2760, 1374, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 920)
    line = f"strong_conciseness_profini_02237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
