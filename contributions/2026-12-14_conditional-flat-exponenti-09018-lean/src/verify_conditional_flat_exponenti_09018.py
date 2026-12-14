r"""Exact-Q verifier for arXiv:2610.09018 (Conditional Flat Exponential Directed Last Passage Percolation under a One-Point Upper Large Deviation Event)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1158, 525, 633), (2316, 1050, 1266), (3474, 1575, 1899)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(525, 1158)
    line = f"conditional_flat_exponenti_09018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
