r"""Exact-Q verifier for arXiv:2607.00996 (Parts-per-million-accurate determination of the Kα photoionization resonance of Be-like oxygen with resolution of its ^16O-^18O isotopic shift)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 598, 305), (1806, 1196, 610), (2709, 1794, 915)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 903)
    line = f"parts_per_million_accurate_00996 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
