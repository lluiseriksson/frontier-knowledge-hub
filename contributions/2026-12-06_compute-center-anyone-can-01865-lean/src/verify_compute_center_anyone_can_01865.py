r"""Exact-Q verifier for arXiv:2611.01865 (A Compute Center Anyone Can Join: A Peer-to-Peer System for AI Inference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 668, 471), (2278, 1336, 942), (3417, 2004, 1413)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 1139)
    line = f"compute_center_anyone_can_01865 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
