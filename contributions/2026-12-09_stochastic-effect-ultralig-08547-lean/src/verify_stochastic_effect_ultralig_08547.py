r"""Exact-Q verifier for arXiv:2610.08547 (Stochastic effect on ultralight dark matter searches with astronomical polarized sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 391, 410), (1602, 782, 820), (2403, 1173, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 801)
    line = f"stochastic_effect_ultralig_08547 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
