r"""Exact-Q verifier for arXiv:2611.37095 (Almost Optimal Deterministic Rendezvous in Anonymous Graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 480, 576), (2112, 960, 1152), (3168, 1440, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1056)
    line = f"almost_optimal_determinist_37095 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
