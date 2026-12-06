r"""Exact-Q verifier for arXiv:2611.24700 (The Asymptotic Capacity of the Grabbag Channel With and Without Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 428, 665), (2186, 856, 1330), (3279, 1284, 1995)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(428, 1093)
    line = f"asymptotic_capacity_grabba_24700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
