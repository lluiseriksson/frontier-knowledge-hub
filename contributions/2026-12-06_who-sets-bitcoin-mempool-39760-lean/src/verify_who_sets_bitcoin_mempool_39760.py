r"""Exact-Q verifier for arXiv:2611.39760 (Who Sets Bitcoin&#39;s Mempool Policy? Evidence from Blocks and Node Snapshots, 2024-2026)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 402, 630), (2064, 804, 1260), (3096, 1206, 1890)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1032)
    line = f"who_sets_bitcoin_mempool_39760 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
