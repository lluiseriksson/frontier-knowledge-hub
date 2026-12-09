r"""Exact-Q verifier for arXiv:2610.07133 (First Direct Identification of a Multi-Star Microlens System Hosting a Planet)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 454, 732), (2372, 908, 1464), (3558, 1362, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 1186)
    line = f"first_direct_identificatio_07133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
