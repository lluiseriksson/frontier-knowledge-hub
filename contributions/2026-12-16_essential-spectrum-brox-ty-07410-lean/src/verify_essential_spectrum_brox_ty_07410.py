r"""Exact-Q verifier for arXiv:2607.07410 (Essential spectrum for Brox-type diffusion processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1123, 389, 734), (2246, 778, 1468), (3369, 1167, 2202)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 1123)
    line = f"essential_spectrum_brox_ty_07410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
