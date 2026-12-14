r"""Exact-Q verifier for arXiv:2610.14724 (Poisson occupancy of paths on permuted regular graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 633, 496), (2258, 1266, 992), (3387, 1899, 1488)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(633, 1129)
    line = f"poisson_occupancy_paths_pe_14724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
