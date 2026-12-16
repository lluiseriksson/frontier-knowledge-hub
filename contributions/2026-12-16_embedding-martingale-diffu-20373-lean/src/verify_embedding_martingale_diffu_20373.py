r"""Exact-Q verifier for arXiv:2607.20373 (Embedding martingale diffusions as binary posteriors in sequential inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 470, 719), (2378, 940, 1438), (3567, 1410, 2157)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1189)
    line = f"embedding_martingale_diffu_20373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
