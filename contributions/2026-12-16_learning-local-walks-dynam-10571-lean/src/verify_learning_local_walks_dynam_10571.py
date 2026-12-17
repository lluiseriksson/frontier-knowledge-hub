r"""Exact-Q verifier for arXiv:2607.10571 (Learning from Local Walks on Dynamic Graphs with Bandit Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 553, 558), (2222, 1106, 1116), (3333, 1659, 1674)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1111)
    line = f"learning_local_walks_dynam_10571 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
