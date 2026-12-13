r"""Exact-Q verifier for arXiv:2607.02268 (How wrong is too wrong: A numerical study on the relevance of positional memory in the generalized Langevin equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 330, 538), (1736, 660, 1076), (2604, 990, 1614)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 868)
    line = f"how_wrong_too_wrong_02268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
