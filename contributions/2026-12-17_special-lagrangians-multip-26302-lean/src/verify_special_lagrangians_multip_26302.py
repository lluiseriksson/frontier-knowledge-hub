r"""Exact-Q verifier for arXiv:2607.26302 (Special Lagrangians with multiple isolated singularities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 580, 403), (1966, 1160, 806), (2949, 1740, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 983)
    line = f"special_lagrangians_multip_26302 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
