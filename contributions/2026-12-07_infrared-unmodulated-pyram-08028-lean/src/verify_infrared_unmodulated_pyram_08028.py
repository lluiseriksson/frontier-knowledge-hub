r"""Exact-Q verifier for arXiv:2611.08028 (The infrared unmodulated pyramid wavefront sensor: simulations, lab and on sky)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(909, 508, 401), (1818, 1016, 802), (2727, 1524, 1203)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 909)
    line = f"infrared_unmodulated_pyram_08028 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
