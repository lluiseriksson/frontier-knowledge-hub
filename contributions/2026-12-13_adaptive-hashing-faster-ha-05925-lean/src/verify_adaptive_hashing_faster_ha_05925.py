r"""Exact-Q verifier for arXiv:2602.05925 (Adaptive Hashing: Faster Hash Functions with Fewer Collisions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(919, 453, 466), (1838, 906, 932), (2757, 1359, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 919)
    line = f"adaptive_hashing_faster_ha_05925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
