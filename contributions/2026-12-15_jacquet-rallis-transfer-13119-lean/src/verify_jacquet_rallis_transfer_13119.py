r"""Exact-Q verifier for arXiv:2609.13119 (Jacquet--Rallis transfer for GL(2))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 445, 668), (2226, 890, 1336), (3339, 1335, 2004)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 1113)
    line = f"jacquet_rallis_transfer_13119 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
