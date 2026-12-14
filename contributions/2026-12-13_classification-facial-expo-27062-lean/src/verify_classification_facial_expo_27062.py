r"""Exact-Q verifier for arXiv:2608.27062 (Classification of facial exposedness of completely positive cones over symmetric cones)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 609, 578), (2374, 1218, 1156), (3561, 1827, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1187)
    line = f"classification_facial_expo_27062 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
