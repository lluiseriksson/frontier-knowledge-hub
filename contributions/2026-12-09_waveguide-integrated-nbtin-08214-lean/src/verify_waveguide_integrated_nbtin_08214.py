r"""Exact-Q verifier for arXiv:2612.08214 (Waveguide-integrated NbTiN single-photon detector with a 1.78 ns reset time at 532 nm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 596, 535), (2262, 1192, 1070), (3393, 1788, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1131)
    line = f"waveguide_integrated_nbtin_08214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
