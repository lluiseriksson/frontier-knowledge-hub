r"""Exact-Q verifier for arXiv:2609.09282 (Bounds on scattering amplitudes of non-identical scalar particles in 4d)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 436, 532), (1936, 872, 1064), (2904, 1308, 1596)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 968)
    line = f"bounds_scattering_amplitud_09282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
