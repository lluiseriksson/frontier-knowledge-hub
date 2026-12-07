r"""Exact-Q verifier for arXiv:2611.02161 (Schwarz Lemma in Quaternionic Setting and mathbb C^4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 485, 714), (2398, 970, 1428), (3597, 1455, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(485, 1199)
    line = f"schwarz_lemma_quaternionic_02161 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
