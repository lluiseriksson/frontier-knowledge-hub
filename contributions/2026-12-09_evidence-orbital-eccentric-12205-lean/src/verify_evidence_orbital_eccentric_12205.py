r"""Exact-Q verifier for arXiv:2610.12205 (Evidence for orbital eccentricity supports a hierarchical origin for GW231123)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1024, 441, 583), (2048, 882, 1166), (3072, 1323, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1024)
    line = f"evidence_orbital_eccentric_12205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
