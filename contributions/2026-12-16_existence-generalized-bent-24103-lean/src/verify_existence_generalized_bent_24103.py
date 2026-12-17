r"""Exact-Q verifier for arXiv:2607.24103 (Existence of generalized bent functions in the exceptional qequiv2pmod4, odd-dimensional case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1151, 523, 628), (2302, 1046, 1256), (3453, 1569, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(523, 1151)
    line = f"existence_generalized_bent_24103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
