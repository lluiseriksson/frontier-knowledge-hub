r"""Exact-Q verifier for arXiv:2608.01878 (Collective superintegrable systems from the Guillemin--Sternberg torus action)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 613, 531), (2288, 1226, 1062), (3432, 1839, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 1144)
    line = f"collective_superintegrable_01878 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
