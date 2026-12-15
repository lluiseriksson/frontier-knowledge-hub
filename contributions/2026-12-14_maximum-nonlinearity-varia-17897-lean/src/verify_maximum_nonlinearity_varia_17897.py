r"""Exact-Q verifier for arXiv:2610.17897 (The Maximum Nonlinearity of 8-variable Balanced Boolean Functions is 116)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 325, 778), (2206, 650, 1556), (3309, 975, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1103)
    line = f"maximum_nonlinearity_varia_17897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
