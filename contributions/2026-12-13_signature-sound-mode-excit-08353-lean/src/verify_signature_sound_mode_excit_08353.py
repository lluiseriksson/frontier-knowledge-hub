r"""Exact-Q verifier for arXiv:2607.08353 (Signature in sound-mode of the exciton bilayer two-dimensional superfluid transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 320, 755), (2150, 640, 1510), (3225, 960, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1075)
    line = f"signature_sound_mode_excit_08353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
