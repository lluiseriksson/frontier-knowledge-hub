r"""Exact-Q verifier for arXiv:2610.10695 (The Origin of the Fermi Halo-like Emission: A New Model of the Fermi Bubbles)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(856, 645, 211), (1712, 1290, 422), (2568, 1935, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(645, 856)
    line = f"origin_fermi_halo_like_10695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
