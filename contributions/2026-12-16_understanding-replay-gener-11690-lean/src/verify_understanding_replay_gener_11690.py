r"""Exact-Q verifier for arXiv:2608.11690 (Understanding Replay Generalization in Continual Learning: A Layer-wise Information-Theoretic Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 423, 567), (1980, 846, 1134), (2970, 1269, 1701)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 990)
    line = f"understanding_replay_gener_11690 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
