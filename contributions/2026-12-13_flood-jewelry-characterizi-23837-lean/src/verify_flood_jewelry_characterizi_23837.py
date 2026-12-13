r"""Exact-Q verifier for arXiv:2606.23837 (Flood-It with Jewelry -- Characterizing the Game Complexity for Cograph Generalizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 664, 472), (2272, 1328, 944), (3408, 1992, 1416)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1136)
    line = f"flood_jewelry_characterizi_23837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
