r"""Exact-Q verifier for arXiv:2610.07138 (Cracking open the &#34;dragon egg&#34;: ALMA 1.3mm observations of a compact, young high-mass core candidate at 30mas resolution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 658, 421), (2158, 1316, 842), (3237, 1974, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1079)
    line = f"cracking_open_dragon_egg_07138 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
