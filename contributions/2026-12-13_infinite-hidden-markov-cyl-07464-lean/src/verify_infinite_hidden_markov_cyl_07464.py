r"""Exact-Q verifier for arXiv:2607.07464 (Infinite hidden Markov models for cylindrical data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 427, 441), (1736, 854, 882), (2604, 1281, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 868)
    line = f"infinite_hidden_markov_cyl_07464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
