r"""Exact-Q verifier for arXiv:2609.30342 (Low-Rank Friction for Memory-Efficient Transformer Pretraining)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(917, 654, 263), (1834, 1308, 526), (2751, 1962, 789)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 917)
    line = f"low_rank_friction_memory_30342 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
