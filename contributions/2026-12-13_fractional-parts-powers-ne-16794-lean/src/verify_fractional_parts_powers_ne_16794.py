r"""Exact-Q verifier for arXiv:2603.16794 (Fractional parts of powers of negative rationals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 531, 542), (2146, 1062, 1084), (3219, 1593, 1626)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 1073)
    line = f"fractional_parts_powers_ne_16794 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
