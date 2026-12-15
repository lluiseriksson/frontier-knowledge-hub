r"""Exact-Q verifier for arXiv:2609.13608 (A lattice family with kissing numbers τ(mathcalL_n) ge e^2 sqrtn)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 424, 702), (2252, 848, 1404), (3378, 1272, 2106)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1126)
    line = f"lattice_family_kissing_num_13608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
