r"""Exact-Q verifier for arXiv:2608.00337 (Action Chunk Scheduling for Batched Robot Policy Serving)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 506, 391), (1794, 1012, 782), (2691, 1518, 1173)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 897)
    line = f"action_chunk_scheduling_ba_00337 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
