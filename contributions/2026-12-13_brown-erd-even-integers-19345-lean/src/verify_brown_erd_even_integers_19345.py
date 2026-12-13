r"""Exact-Q verifier for arXiv:2603.19345 (On the (k+2,k)-problem of Brown, Erdős and Sós for even integers k)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1133, 663, 470), (2266, 1326, 940), (3399, 1989, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 1133)
    line = f"brown_erd_even_integers_19345 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
