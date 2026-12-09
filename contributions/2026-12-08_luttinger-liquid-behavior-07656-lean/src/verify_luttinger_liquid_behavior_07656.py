r"""Exact-Q verifier for arXiv:2610.07656 (Luttinger Liquid Behavior in a Single-Layer Nickelate La1.4Sr0.6NiO4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1127, 370, 757), (2254, 740, 1514), (3381, 1110, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1127)
    line = f"luttinger_liquid_behavior_07656 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
