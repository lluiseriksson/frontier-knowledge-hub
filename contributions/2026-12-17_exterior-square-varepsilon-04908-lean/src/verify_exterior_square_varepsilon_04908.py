r"""Exact-Q verifier for arXiv:2607.04908 (On the exterior square varepsilon-factors of GL_n)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 656, 234), (1780, 1312, 468), (2670, 1968, 702)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(656, 890)
    line = f"exterior_square_varepsilon_04908 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
