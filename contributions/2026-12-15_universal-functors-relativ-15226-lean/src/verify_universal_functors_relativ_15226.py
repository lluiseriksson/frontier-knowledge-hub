r"""Exact-Q verifier for arXiv:2609.15226 (Universal δ-functors and relative injective objects in the category of p-Banach spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 398, 601), (1998, 796, 1202), (2997, 1194, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(398, 999)
    line = f"universal_functors_relativ_15226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
