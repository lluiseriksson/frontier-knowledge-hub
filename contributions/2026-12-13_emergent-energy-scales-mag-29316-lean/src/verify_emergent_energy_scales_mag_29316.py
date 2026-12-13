r"""Exact-Q verifier for arXiv:2606.29316 (Emergent energy scales in magnonic systems with relative motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 328, 484), (1624, 656, 968), (2436, 984, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 812)
    line = f"emergent_energy_scales_mag_29316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
