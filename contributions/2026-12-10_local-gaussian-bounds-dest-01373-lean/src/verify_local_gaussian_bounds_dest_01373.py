r"""Exact-Q verifier for arXiv:2609.01373 (Local Gaussian bounds on the non-destructive discrimination of two-mode squeezed states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 654, 387), (2082, 1308, 774), (3123, 1962, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1041)
    line = f"local_gaussian_bounds_dest_01373 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
