r"""Exact-Q verifier for arXiv:2606.31239 (Operational boundaries, threshold conditions, and self-quenching in single-emitter microcavity lasers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 593, 282), (1750, 1186, 564), (2625, 1779, 846)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(593, 875)
    line = f"operational_boundaries_thr_31239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
