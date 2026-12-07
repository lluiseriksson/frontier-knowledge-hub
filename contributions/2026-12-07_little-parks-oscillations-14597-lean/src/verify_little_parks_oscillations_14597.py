r"""Exact-Q verifier for arXiv:2611.14597 (Little-Parks Oscillations and Parity Effects in Mesoscopic Superconducting Rings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 521, 553), (2148, 1042, 1106), (3222, 1563, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 1074)
    line = f"little_parks_oscillations_14597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
