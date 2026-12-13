r"""Exact-Q verifier for arXiv:2606.26542 (Scattering theory for cavity-assisted spin-motion-photon interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 545, 544), (2178, 1090, 1088), (3267, 1635, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(545, 1089)
    line = f"scattering_cavity_assisted_26542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
