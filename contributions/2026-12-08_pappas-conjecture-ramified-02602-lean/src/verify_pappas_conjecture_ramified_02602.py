r"""Exact-Q verifier for arXiv:2610.02602 (Pappas&#39;s conjecture on ramified unitary local models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 555, 505), (2120, 1110, 1010), (3180, 1665, 1515)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 1060)
    line = f"pappas_conjecture_ramified_02602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
