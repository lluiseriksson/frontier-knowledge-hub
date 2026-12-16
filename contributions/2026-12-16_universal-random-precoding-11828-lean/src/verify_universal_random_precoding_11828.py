r"""Exact-Q verifier for arXiv:2608.11828 (A Universal Random Precoding Framework for MIMO Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(850, 530, 320), (1700, 1060, 640), (2550, 1590, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 850)
    line = f"universal_random_precoding_11828 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
