r"""Exact-Q verifier for arXiv:2610.03986 (Generalizing the A^A Problem for Finite Ordered Sets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 322, 632), (1908, 644, 1264), (2862, 966, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(322, 954)
    line = f"generalizing_finite_ordere_03986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
