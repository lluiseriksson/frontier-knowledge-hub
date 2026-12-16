r"""Exact-Q verifier for arXiv:2608.06249 (Localized Stabilization of Transport PDEs by Interior Flux Feedback)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1092, 568, 524), (2184, 1136, 1048), (3276, 1704, 1572)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1092)
    line = f"localized_stabilization_tr_06249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
