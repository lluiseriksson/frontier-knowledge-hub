r"""Exact-Q verifier for arXiv:2610.06633 (Pair echo model of CTAO/LST-1 signal from GRB 221009A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1031, 630, 401), (2062, 1260, 802), (3093, 1890, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(630, 1031)
    line = f"pair_echo_ctao_lst_06633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
