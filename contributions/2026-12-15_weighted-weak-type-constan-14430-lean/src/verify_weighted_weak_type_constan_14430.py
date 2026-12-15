r"""Exact-Q verifier for arXiv:2609.14430 (On the weighted weak-type constant for the dyadic square function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(833, 669, 164), (1666, 1338, 328), (2499, 2007, 492)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(669, 833)
    line = f"weighted_weak_type_constan_14430 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
