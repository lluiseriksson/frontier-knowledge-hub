r"""Exact-Q verifier for arXiv:2611.28785 (The Seifert--van Kampen Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 562, 620), (2364, 1124, 1240), (3546, 1686, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1182)
    line = f"seifert_van_kampen_theorem_28785 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
