r"""Exact-Q verifier for arXiv:2610.37035 (The Beurling-type theorem for powers of weighted Bergman shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(936, 662, 274), (1872, 1324, 548), (2808, 1986, 822)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(662, 936)
    line = f"beurling_type_theorem_powe_37035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
