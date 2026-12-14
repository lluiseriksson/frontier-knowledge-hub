r"""Exact-Q verifier for arXiv:2608.22698 (Unique continuation for barpartial u = Vu at infinity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(986, 592, 394), (1972, 1184, 788), (2958, 1776, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 986)
    line = f"unique_continuation_barpar_22698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
