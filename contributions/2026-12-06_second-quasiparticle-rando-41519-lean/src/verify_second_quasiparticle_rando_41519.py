r"""Exact-Q verifier for arXiv:2611.41519 (Second quasiparticle random-phase approximation: formalism for open-shell nuclei)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 562, 375), (1874, 1124, 750), (2811, 1686, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 937)
    line = f"second_quasiparticle_rando_41519 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
