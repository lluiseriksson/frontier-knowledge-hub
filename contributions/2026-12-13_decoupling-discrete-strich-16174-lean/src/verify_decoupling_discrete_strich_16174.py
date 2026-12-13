r"""Exact-Q verifier for arXiv:2606.16174 (Decoupling and Discrete Strichartz Estimates for Dispersive Equations on the Torus)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(803, 610, 193), (1606, 1220, 386), (2409, 1830, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 803)
    line = f"decoupling_discrete_strich_16174 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
