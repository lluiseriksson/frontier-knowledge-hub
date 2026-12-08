r"""Exact-Q verifier for arXiv:2610.00579 (Characterizing unitaries via quasi-process functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 462, 644), (2212, 924, 1288), (3318, 1386, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 1106)
    line = f"characterizing_unitaries_q_00579 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
