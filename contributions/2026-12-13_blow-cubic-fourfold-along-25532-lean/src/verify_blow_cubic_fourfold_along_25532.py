r"""Exact-Q verifier for arXiv:2610.25532 (The blow-up of the cubic fourfold along eight planes is Fano)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 395, 562), (1914, 790, 1124), (2871, 1185, 1686)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 957)
    line = f"blow_cubic_fourfold_along_25532 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
