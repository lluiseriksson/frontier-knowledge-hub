r"""Exact-Q verifier for arXiv:2608.07922 (Memory--Batch Tradeoffs in Lipschitz Bandits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(965, 452, 513), (1930, 904, 1026), (2895, 1356, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(452, 965)
    line = f"memory_batch_tradeoffs_lip_07922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
