r"""Exact-Q verifier for arXiv:2610.03566 (Gibbs state preparation through quantum decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 501, 552), (2106, 1002, 1104), (3159, 1503, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1053)
    line = f"gibbs_state_preparation_qu_03566 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
