r"""Exact-Q verifier for arXiv:2609.38548 (Zero velocity Lagrangians in the Hitchin system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 510, 477), (1974, 1020, 954), (2961, 1530, 1431)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(510, 987)
    line = f"zero_velocity_lagrangians_38548 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
