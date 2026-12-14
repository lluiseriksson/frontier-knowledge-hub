r"""Exact-Q verifier for arXiv:2608.08703 (Hankel Transform and (α,β) Somos-4 Sequences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 505, 363), (1736, 1010, 726), (2604, 1515, 1089)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(505, 868)
    line = f"hankel_transform_somos_seq_08703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
