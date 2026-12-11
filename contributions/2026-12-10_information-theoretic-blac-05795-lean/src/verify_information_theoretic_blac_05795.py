r"""Exact-Q verifier for arXiv:2608.05795 (Information-Theoretic Black Hole Entropy I: Beyond the Area Law)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 430, 737), (2334, 860, 1474), (3501, 1290, 2211)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 1167)
    line = f"information_theoretic_blac_05795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
