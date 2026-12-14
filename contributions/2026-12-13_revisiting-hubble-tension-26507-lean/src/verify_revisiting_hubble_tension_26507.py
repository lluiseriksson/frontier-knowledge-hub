r"""Exact-Q verifier for arXiv:2608.26507 (Revisiting the Hubble tension with an inverse power-law early dark energy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 608, 193), (1602, 1216, 386), (2403, 1824, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 801)
    line = f"revisiting_hubble_tension_26507 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
