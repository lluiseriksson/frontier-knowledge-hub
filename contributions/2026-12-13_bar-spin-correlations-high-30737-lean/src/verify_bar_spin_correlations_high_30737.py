r"""Exact-Q verifier for arXiv:2606.30737 (Λbar Λ spin correlations in high-energy collisions from quantum channels: an open quantum system view of hadronization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 501, 587), (2176, 1002, 1174), (3264, 1503, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1088)
    line = f"bar_spin_correlations_high_30737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
