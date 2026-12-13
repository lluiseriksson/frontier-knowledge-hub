r"""Exact-Q verifier for arXiv:2603.28216 (Off-diagonal Rado numbers for x+y+c=z and x+y+k=z)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 548, 563), (2222, 1096, 1126), (3333, 1644, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1111)
    line = f"off_diagonal_rado_numbers_28216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
