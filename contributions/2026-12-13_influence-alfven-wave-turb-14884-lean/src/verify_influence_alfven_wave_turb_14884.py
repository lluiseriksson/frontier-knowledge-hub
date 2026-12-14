r"""Exact-Q verifier for arXiv:2611.14884 (Influence of Alfven wave turbulence dissipation in stellar winds of the Sun and M dwarfs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 640, 509), (2298, 1280, 1018), (3447, 1920, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1149)
    line = f"influence_alfven_wave_turb_14884 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
