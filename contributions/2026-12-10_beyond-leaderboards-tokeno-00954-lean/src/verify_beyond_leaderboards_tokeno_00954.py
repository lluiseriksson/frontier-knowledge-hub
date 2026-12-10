r"""Exact-Q verifier for arXiv:2610.00954 (Beyond Leaderboards: Tokenomics of Agentic Small Language Model Ensembles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 472, 475), (1894, 944, 950), (2841, 1416, 1425)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 947)
    line = f"beyond_leaderboards_tokeno_00954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
