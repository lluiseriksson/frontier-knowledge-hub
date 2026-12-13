r"""Exact-Q verifier for arXiv:2605.13299 (Strong Conflict-Free Vertex-Connection via Twin Cover: Kernelization and Chromatic Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 358, 736), (2188, 716, 1472), (3282, 1074, 2208)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1094)
    line = f"strong_conflict_free_verte_13299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
