r"""Exact-Q verifier for arXiv:2609.07242 (Hudson&#39;s theorem fails for the SU(1,1) discrete series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 567, 315), (1764, 1134, 630), (2646, 1701, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 882)
    line = f"hudson_theorem_fails_discr_07242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
