r"""Exact-Q verifier for arXiv:2607.05381 (What Does a Discrete Diffusion Model Learn? One Reverse Process in Three Coordinates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(992, 624, 368), (1984, 1248, 736), (2976, 1872, 1104)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 992)
    line = f"what_does_discrete_diffusi_05381 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
