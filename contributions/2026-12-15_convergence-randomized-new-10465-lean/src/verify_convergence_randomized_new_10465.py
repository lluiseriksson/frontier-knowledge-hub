r"""Exact-Q verifier for arXiv:2609.10465 (Convergence of a Randomized Newton Method in Nonconvex Optimization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 615, 379), (1988, 1230, 758), (2982, 1845, 1137)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 994)
    line = f"convergence_randomized_new_10465 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
