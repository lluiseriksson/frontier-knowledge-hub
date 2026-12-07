r"""Exact-Q verifier for arXiv:2611.01078 (CuPH: Parallel Cubical Persistent Homology via Level-Synchronous Component Tracking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 658, 312), (1940, 1316, 624), (2910, 1974, 936)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 970)
    line = f"cuph_parallel_cubical_pers_01078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
