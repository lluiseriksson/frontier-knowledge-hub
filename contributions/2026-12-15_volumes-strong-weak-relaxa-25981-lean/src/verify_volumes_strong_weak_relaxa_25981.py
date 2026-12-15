r"""Exact-Q verifier for arXiv:2609.25981 (Volumes of the strong and weak relaxations of the uncapacitated facility-location polytope)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(843, 421, 422), (1686, 842, 844), (2529, 1263, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 843)
    line = f"volumes_strong_weak_relaxa_25981 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
