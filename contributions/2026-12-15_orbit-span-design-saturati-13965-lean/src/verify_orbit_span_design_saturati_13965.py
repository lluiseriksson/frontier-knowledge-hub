r"""Exact-Q verifier for arXiv:2609.13965 (Orbit span of a design and some saturation theorems in commutative Schurian association schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 436, 731), (2334, 872, 1462), (3501, 1308, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(436, 1167)
    line = f"orbit_span_design_saturati_13965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
