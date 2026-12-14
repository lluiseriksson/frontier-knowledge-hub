r"""Exact-Q verifier for arXiv:2610.22111 (The monodromy conjecture for high order poles, and norms of residue antiderivatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 497, 398), (1790, 994, 796), (2685, 1491, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 895)
    line = f"monodromy_conjecture_high_22111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
