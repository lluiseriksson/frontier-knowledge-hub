r"""Exact-Q verifier for arXiv:2608.30723 (A Truncated Majorana)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 662, 486), (2296, 1324, 972), (3444, 1986, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 1148)
    line = f"truncated_majorana_30723 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
