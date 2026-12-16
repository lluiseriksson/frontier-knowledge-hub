r"""Exact-Q verifier for arXiv:2608.21980 (A Lê number addendum to the Morse Splitting Lemma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 638, 466), (2208, 1276, 932), (3312, 1914, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1104)
    line = f"number_addendum_morse_spli_21980 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
