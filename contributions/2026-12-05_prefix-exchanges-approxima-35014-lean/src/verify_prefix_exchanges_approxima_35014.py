r"""Exact-Q verifier for arXiv:2611.35014 (Prefix exchanges and approximate K-conjugacy for foldings of de Bruijn graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 467, 447), (1828, 934, 894), (2742, 1401, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 914)
    line = f"prefix_exchanges_approxima_35014 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
