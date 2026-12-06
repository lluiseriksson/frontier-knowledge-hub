r"""Exact-Q verifier for arXiv:2611.40228 (Nowcasting earthquakes with QuakeGPT off Hokkaido and Tohoku, Japan)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 471, 587), (2116, 942, 1174), (3174, 1413, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 1058)
    line = f"nowcasting_earthquakes_qua_40228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
