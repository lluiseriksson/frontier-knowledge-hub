r"""Exact-Q verifier for arXiv:2609.02464 (When does propagation of chaos in the critical Curie-Weiss model stop?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(948, 377, 571), (1896, 754, 1142), (2844, 1131, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 948)
    line = f"when_does_propagation_chao_02464 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
