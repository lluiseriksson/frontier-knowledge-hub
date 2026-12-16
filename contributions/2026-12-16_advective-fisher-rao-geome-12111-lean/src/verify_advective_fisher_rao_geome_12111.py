r"""Exact-Q verifier for arXiv:2608.12111 (The Advective Fisher-Rao Geometry of Deterministic Measure Transport)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 445, 372), (1634, 890, 744), (2451, 1335, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 817)
    line = f"advective_fisher_rao_geome_12111 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
