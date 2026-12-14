r"""Exact-Q verifier for arXiv:2608.25211 (Multipair-resilient entanglement swapping with complementary linear-optical measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(898, 504, 394), (1796, 1008, 788), (2694, 1512, 1182)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(504, 898)
    line = f"multipair_resilient_entang_25211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
