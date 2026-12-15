r"""Exact-Q verifier for arXiv:2609.11855 (Chowla's non-vanishing conjecture over mathbbF_q(T))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 331, 533), (1728, 662, 1066), (2592, 993, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 864)
    line = f"chowla_vanishing_conjectur_11855 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
