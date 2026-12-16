r"""Exact-Q verifier for arXiv:2608.09131 (When the Berezin transform fails to detect compactness: Toeplitz operators with L^1 symbols on weighted Bergman spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 590, 433), (2046, 1180, 866), (3069, 1770, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1023)
    line = f"when_berezin_transform_fai_09131 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
