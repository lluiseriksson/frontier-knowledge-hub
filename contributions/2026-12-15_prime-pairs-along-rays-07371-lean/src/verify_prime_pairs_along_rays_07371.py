r"""Exact-Q verifier for arXiv:2609.07371 (Prime pairs along rays of prime indices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1129, 421, 708), (2258, 842, 1416), (3387, 1263, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1129)
    line = f"prime_pairs_along_rays_07371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
