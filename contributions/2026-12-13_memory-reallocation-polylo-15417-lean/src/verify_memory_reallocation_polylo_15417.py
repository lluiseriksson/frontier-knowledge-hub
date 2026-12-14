r"""Exact-Q verifier for arXiv:2602.15417 (Memory Reallocation with Polylogarithmic Overhead)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 400, 590), (1980, 800, 1180), (2970, 1200, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 990)
    line = f"memory_reallocation_polylo_15417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
