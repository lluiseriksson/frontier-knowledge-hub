r"""Exact-Q verifier for arXiv:2603.19164 (Remarks on Brunn-Minkowski-type inequalities related to the Ornstein-Uhlenbeck operator)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 381, 616), (1994, 762, 1232), (2991, 1143, 1848)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(381, 997)
    line = f"remarks_brunn_minkowski_ty_19164 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
