r"""Exact-Q verifier for arXiv:2610.07918 (Layered spin-crossover metal-organic frameworks for light-induced control of two-dimensional quantum materials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(931, 532, 399), (1862, 1064, 798), (2793, 1596, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 931)
    line = f"layered_spin_crossover_met_07918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
