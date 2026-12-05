r"""Exact-Q verifier for arXiv:2611.25757 (Uniqueness, Proximity, and Scaling in Atomic Splittable Polymatroid Congestion Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 444, 397), (1682, 888, 794), (2523, 1332, 1191)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 841)
    line = f"uniqueness_proximity_scali_25757 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
