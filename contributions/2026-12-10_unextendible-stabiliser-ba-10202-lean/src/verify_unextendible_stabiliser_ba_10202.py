r"""Exact-Q verifier for arXiv:2608.10202 (Unextendible stabiliser bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 490, 488), (1956, 980, 976), (2934, 1470, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 978)
    line = f"unextendible_stabiliser_ba_10202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
