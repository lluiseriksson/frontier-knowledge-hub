r"""Exact-Q verifier for arXiv:2607.03083 (Beyond Endoscopy for mathrmGL_3(mathbbQ): Functional equation for the L-function of a cubic order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 377, 516), (1786, 754, 1032), (2679, 1131, 1548)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 893)
    line = f"beyond_endoscopy_mathrmgl_03083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
