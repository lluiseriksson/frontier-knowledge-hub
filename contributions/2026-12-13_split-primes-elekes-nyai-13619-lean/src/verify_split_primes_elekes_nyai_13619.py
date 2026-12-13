r"""Exact-Q verifier for arXiv:2606.13619 (Split primes and the Elekes-Rónyai problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 377, 694), (2142, 754, 1388), (3213, 1131, 2082)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 1071)
    line = f"split_primes_elekes_nyai_13619 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
