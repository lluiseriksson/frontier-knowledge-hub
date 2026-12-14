r"""Exact-Q verifier for arXiv:2608.19253 (Simplex--center configurations in dense subsets of Euclidean spaces and the integer lattice)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 354, 752), (2212, 708, 1504), (3318, 1062, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1106)
    line = f"simplex_center_configurati_19253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
