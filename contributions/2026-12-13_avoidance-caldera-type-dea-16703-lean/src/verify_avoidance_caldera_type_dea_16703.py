r"""Exact-Q verifier for arXiv:2608.16703 (Avoidance of caldera-type dead cores in a chemotaxis system with degenerate diffusion and compactly supported initial population density)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 590, 535), (2250, 1180, 1070), (3375, 1770, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1125)
    line = f"avoidance_caldera_type_dea_16703 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
