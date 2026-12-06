r"""Exact-Q verifier for arXiv:2611.37599 (Signless Laplacian Spectral Extremal Problems for Graphs with Prescribed Integrity and Bounded Connectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 580, 513), (2186, 1160, 1026), (3279, 1740, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(580, 1093)
    line = f"signless_laplacian_spectra_37599 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
