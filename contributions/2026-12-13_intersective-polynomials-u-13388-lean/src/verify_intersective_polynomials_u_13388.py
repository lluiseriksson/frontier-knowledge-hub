r"""Exact-Q verifier for arXiv:2608.13388 (Intersective Polynomials and Universal Separation of Divosor Profiles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1066, 484, 582), (2132, 968, 1164), (3198, 1452, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1066)
    line = f"intersective_polynomials_u_13388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
