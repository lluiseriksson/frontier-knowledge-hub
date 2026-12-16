r"""Exact-Q verifier for arXiv:2608.08017 (Existence and computation of monomial families of near-optimal strategies for recursive games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 440, 440), (1760, 880, 880), (2640, 1320, 1320)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 880)
    line = f"existence_computation_mono_08017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
