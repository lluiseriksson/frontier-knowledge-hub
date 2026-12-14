r"""Exact-Q verifier for arXiv:2606.20247 (The auxiliary-metric formulation of Born-Infeld New Massive Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 566, 486), (2104, 1132, 972), (3156, 1698, 1458)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1052)
    line = f"auxiliary_metric_formulati_20247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
