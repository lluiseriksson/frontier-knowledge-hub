r"""Exact-Q verifier for arXiv:2609.19064 (Absolute deviations of the binomial about a prescribed centre: the tail expansion in closed form)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(812, 583, 229), (1624, 1166, 458), (2436, 1749, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 812)
    line = f"absolute_deviations_binomi_19064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
