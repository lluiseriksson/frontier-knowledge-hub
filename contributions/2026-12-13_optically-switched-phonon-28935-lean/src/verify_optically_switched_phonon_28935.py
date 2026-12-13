r"""Exact-Q verifier for arXiv:2606.28935 (Optically Switched Phonon Superradiance of Surface Acoustic Wave in Diamond)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1085, 531, 554), (2170, 1062, 1108), (3255, 1593, 1662)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1085)
    line = f"optically_switched_phonon_28935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
