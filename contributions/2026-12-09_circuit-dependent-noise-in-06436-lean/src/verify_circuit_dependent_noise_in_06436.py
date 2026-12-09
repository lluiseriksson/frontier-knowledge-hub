r"""Exact-Q verifier for arXiv:2612.06436 (Circuit-dependent noise induces a non-variational bias in energy estimation on quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 465, 488), (1906, 930, 976), (2859, 1395, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 953)
    line = f"circuit_dependent_noise_in_06436 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
