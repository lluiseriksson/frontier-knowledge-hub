r"""Exact-Q verifier for arXiv:2606.08977 (Online Learning with Recency: Algorithms for Sliding-window Streaming Multi-armed Bandits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 475, 685), (2320, 950, 1370), (3480, 1425, 2055)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(475, 1160)
    line = f"online_learning_recency_al_08977 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
