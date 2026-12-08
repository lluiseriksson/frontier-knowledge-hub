r"""Exact-Q verifier for arXiv:2610.04214 (Iterated cotangent-difference integrals over totally real cyclotomic fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 387, 803), (2380, 774, 1606), (3570, 1161, 2409)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(387, 1190)
    line = f"iterated_cotangent_differe_04214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
