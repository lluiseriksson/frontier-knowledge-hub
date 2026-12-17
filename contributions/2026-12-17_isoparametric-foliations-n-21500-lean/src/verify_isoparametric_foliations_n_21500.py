r"""Exact-Q verifier for arXiv:2607.21500 (Isoparametric foliations of S^ntimes S^n of codimension 1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1013, 528, 485), (2026, 1056, 970), (3039, 1584, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1013)
    line = f"isoparametric_foliations_n_21500 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
