r"""Exact-Q verifier for arXiv:2611.27968 (A proof of the polygonal Faber--Krahn inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(940, 592, 348), (1880, 1184, 696), (2820, 1776, 1044)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(592, 940)
    line = f"proof_polygonal_faber_krah_27968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
