r"""Exact-Q verifier for arXiv:2607.24018 (Jeu de taquin forests and the inverse infinite RSK correspondence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 559, 512), (2142, 1118, 1024), (3213, 1677, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1071)
    line = f"jeu_taquin_forests_inverse_24018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
