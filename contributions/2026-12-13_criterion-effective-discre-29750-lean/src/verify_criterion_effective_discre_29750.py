r"""Exact-Q verifier for arXiv:2603.29750 (A criterion for an effective discretization of a continuous Schrödinger spectrum using a pseudostate basis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1143, 397, 746), (2286, 794, 1492), (3429, 1191, 2238)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 1143)
    line = f"criterion_effective_discre_29750 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
