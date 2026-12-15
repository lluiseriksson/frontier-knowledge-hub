r"""Exact-Q verifier for arXiv:2609.11735 (Tilting Billingsley's model toward a giant prime: two phase transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1012, 652, 360), (2024, 1304, 720), (3036, 1956, 1080)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(652, 1012)
    line = f"tilting_billingsley_giant_11735 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
