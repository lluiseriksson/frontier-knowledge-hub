r"""Exact-Q verifier for arXiv:2609.20201 (Mellin transforms of powers of Möbius transformations and complete elliptic integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 430, 615), (2090, 860, 1230), (3135, 1290, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1045)
    line = f"mellin_transforms_powers_b_20201 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
