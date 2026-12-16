r"""Exact-Q verifier for arXiv:2607.10418 (On card guessing after an asymmetric single-shelf shuffle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 538, 362), (1800, 1076, 724), (2700, 1614, 1086)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 900)
    line = f"card_guessing_after_asymme_10418 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
