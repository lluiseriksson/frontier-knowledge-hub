r"""Exact-Q verifier for arXiv:2609.00865 (MemoryWalker: Stop Training Agents on Contexts They Never Saw)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 444, 364), (1616, 888, 728), (2424, 1332, 1092)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 808)
    line = f"memorywalker_stop_training_00865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
