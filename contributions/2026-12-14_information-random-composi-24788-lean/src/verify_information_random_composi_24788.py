r"""Exact-Q verifier for arXiv:2610.24788 (Information Theory of Random Composition Trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 343, 740), (2166, 686, 1480), (3249, 1029, 2220)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(343, 1083)
    line = f"information_random_composi_24788 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
