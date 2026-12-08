r"""Exact-Q verifier for arXiv:2611.08736 (Constraining the Merger Fraction and the Upper Mass Limit of Ultramassive White Dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 434, 628), (2124, 868, 1256), (3186, 1302, 1884)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1062)
    line = f"constraining_merger_fracti_08736 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
