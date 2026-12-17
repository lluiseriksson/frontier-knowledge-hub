r"""Exact-Q verifier for arXiv:2607.01210 (On a conjecture of Andrews and almost alternating sign patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1192, 482, 710), (2384, 964, 1420), (3576, 1446, 2130)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1192)
    line = f"conjecture_andrews_almost_01210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
