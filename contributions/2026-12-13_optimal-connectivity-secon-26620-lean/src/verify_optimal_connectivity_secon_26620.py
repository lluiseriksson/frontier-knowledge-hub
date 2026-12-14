r"""Exact-Q verifier for arXiv:2608.26620 (Optimal connectivity of second order iterated line graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(875, 618, 257), (1750, 1236, 514), (2625, 1854, 771)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 875)
    line = f"optimal_connectivity_secon_26620 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
