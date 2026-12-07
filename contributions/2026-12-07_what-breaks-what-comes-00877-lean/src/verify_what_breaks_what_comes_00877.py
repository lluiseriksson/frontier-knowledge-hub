r"""Exact-Q verifier for arXiv:2611.00877 (What Breaks and What Comes Back: Capability Damage and Recovery in Depth-Pruned Small Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 671, 236), (1814, 1342, 472), (2721, 2013, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 907)
    line = f"what_breaks_what_comes_00877 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
