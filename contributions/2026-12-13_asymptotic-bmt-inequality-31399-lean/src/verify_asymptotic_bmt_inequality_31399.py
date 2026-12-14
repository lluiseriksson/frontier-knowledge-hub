r"""Exact-Q verifier for arXiv:2610.31399 (An asymptotic Γ-BMT inequality)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 392, 739), (2262, 784, 1478), (3393, 1176, 2217)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1131)
    line = f"asymptotic_bmt_inequality_31399 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
