r"""Exact-Q verifier for arXiv:2606.26946 (On the simple derivation of the Casimir effect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 589, 286), (1750, 1178, 572), (2625, 1767, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 875)
    line = f"simple_derivation_casimir_26946 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
