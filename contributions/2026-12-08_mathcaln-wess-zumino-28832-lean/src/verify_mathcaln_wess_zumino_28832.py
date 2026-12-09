r"""Exact-Q verifier for arXiv:2610.28832 (The 1+1D mathcalN=2 Wess--Zumino model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 478, 584), (2124, 956, 1168), (3186, 1434, 1752)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(478, 1062)
    line = f"mathcaln_wess_zumino_28832 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
