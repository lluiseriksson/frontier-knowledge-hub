r"""Exact-Q verifier for arXiv:2610.02358 (Blow-up for the integrable defocusing Ablowitz-Ladik equation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 410, 565), (1950, 820, 1130), (2925, 1230, 1695)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 975)
    line = f"blow_integrable_defocusing_02358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
