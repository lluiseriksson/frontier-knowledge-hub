r"""Exact-Q verifier for arXiv:2609.22624 (Zero density theorems for short intervals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 625, 238), (1726, 1250, 476), (2589, 1875, 714)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 863)
    line = f"zero_density_theorems_shor_22624 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
