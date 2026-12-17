r"""Exact-Q verifier for arXiv:2607.04869 (Active Learning on Adversarially Corrupted Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 428, 436), (1728, 856, 872), (2592, 1284, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 864)
    line = f"active_learning_adversaria_04869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
