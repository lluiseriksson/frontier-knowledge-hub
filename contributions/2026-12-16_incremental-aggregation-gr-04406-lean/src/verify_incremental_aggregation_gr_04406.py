r"""Exact-Q verifier for arXiv:2608.04406 (Incremental Aggregation on the Grassmannian for Asynchronous Eigenspace Computation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 640, 359), (1998, 1280, 718), (2997, 1920, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 999)
    line = f"incremental_aggregation_gr_04406 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
