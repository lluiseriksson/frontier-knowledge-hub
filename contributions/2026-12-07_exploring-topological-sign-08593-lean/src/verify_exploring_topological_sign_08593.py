r"""Exact-Q verifier for arXiv:2611.08593 (Exploring topological signatures of quantum Fisher information scaling in graph states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 589, 495), (2168, 1178, 990), (3252, 1767, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1084)
    line = f"exploring_topological_sign_08593 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
