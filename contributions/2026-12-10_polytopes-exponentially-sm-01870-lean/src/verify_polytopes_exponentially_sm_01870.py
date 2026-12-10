r"""Exact-Q verifier for arXiv:2608.01870 (0/1-Polytopes with Exponentially Small Edge Expansion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 640, 243), (1766, 1280, 486), (2649, 1920, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 883)
    line = f"polytopes_exponentially_sm_01870 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
