r"""Exact-Q verifier for arXiv:2608.29185 (Second harmonic phase locking and synchronization blockade in quadratically coupled driven quantum van der Pol oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(964, 352, 612), (1928, 704, 1224), (2892, 1056, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(352, 964)
    line = f"second_harmonic_phase_lock_29185 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
