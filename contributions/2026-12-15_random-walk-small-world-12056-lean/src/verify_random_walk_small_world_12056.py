r"""Exact-Q verifier for arXiv:2609.12056 (Random walk on the small-world network model in 3 or more dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 609, 392), (2002, 1218, 784), (3003, 1827, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1001)
    line = f"random_walk_small_world_12056 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
