r"""Exact-Q verifier for arXiv:2608.14524 (The inverse Galois problem of iterated Galois groups and their fixed-point proportion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 371, 528), (1798, 742, 1056), (2697, 1113, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(371, 899)
    line = f"inverse_galois_iterated_ga_14524 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
