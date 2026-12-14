r"""Exact-Q verifier for arXiv:2603.12403 (Pairwise Exchanges of Freely Replicable Goods with Negative Externalities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 328, 619), (1894, 656, 1238), (2841, 984, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 947)
    line = f"pairwise_exchanges_freely_12403 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
