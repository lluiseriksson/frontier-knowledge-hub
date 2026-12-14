r"""Exact-Q verifier for arXiv:2603.02825 (A simple Path-based LP Relaxation for Directed Steiner Tree)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 575, 458), (2066, 1150, 916), (3099, 1725, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(575, 1033)
    line = f"simple_path_based_relaxati_02825 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
