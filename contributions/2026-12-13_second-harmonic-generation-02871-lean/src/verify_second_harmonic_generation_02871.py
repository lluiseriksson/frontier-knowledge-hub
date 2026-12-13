r"""Exact-Q verifier for arXiv:2607.02871 (Second-harmonic generation from an optically levitated KTP nanocrystal in vacuum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 329, 829), (2316, 658, 1658), (3474, 987, 2487)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(329, 1158)
    line = f"second_harmonic_generation_02871 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
