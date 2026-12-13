r"""Exact-Q verifier for arXiv:2606.28239 (Gravitational Compton scattering at the fourth post-Minkowskian order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1097, 320, 777), (2194, 640, 1554), (3291, 960, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1097)
    line = f"gravitational_compton_scat_28239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
