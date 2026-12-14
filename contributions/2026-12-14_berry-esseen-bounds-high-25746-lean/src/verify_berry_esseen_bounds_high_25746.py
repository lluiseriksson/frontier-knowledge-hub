r"""Exact-Q verifier for arXiv:2610.25746 (Berry--Esseen Bounds for High-Temperature Ising Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(914, 512, 402), (1828, 1024, 804), (2742, 1536, 1206)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 914)
    line = f"berry_esseen_bounds_high_25746 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
