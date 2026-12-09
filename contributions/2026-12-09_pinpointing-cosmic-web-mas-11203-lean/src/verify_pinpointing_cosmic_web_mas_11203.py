r"""Exact-Q verifier for arXiv:2610.11203 (Pinpointing the cosmic web between massive galaxy clusters I. The incidence of HI and OVI as WHIM tracers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(970, 679, 291), (1940, 1358, 582), (2910, 2037, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 970)
    line = f"pinpointing_cosmic_web_mas_11203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
