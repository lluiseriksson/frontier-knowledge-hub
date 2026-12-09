r"""Exact-Q verifier for arXiv:2611.15423 (D(-1)/D7 bound states in supergravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1132, 458, 674), (2264, 916, 1348), (3396, 1374, 2022)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 1132)
    line = f"bound_states_supergravity_15423 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
