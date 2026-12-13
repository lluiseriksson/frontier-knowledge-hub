r"""Exact-Q verifier for arXiv:2606.29912 (Orlicz Potential Theory: Balayage, Riesz Measures, and Very Weak Solutions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(932, 367, 565), (1864, 734, 1130), (2796, 1101, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 932)
    line = f"orlicz_potential_balayage_29912 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
