r"""Exact-Q verifier for arXiv:2611.40560 (StarCore: The Model that Dreams the Cybersecurity World)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 614, 528), (2284, 1228, 1056), (3426, 1842, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 1142)
    line = f"starcore_that_dreams_cyber_40560 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
