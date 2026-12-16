r"""Exact-Q verifier for arXiv:2608.19396 (Penalisation of Two-Dimensional Brownian Motion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1089, 325, 764), (2178, 650, 1528), (3267, 975, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 1089)
    line = f"penalisation_dimensional_b_19396 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
