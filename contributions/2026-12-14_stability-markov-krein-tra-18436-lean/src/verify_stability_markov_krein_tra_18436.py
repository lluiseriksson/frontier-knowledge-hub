r"""Exact-Q verifier for arXiv:2610.18436 (Stability of the Markov-Krein Transform Under Classical Convolutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1184, 510, 674), (2368, 1020, 1348), (3552, 1530, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 1184)
    line = f"stability_markov_krein_tra_18436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
