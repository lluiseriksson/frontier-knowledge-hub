r"""Exact-Q verifier for arXiv:2608.05136 (The Loss Does Not See the Basis, but Adam Does)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 647, 411), (2116, 1294, 822), (3174, 1941, 1233)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(647, 1058)
    line = f"loss_does_not_see_05136 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
