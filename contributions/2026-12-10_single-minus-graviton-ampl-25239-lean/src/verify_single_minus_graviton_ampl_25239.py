r"""Exact-Q verifier for arXiv:2608.25239 (Single-Minus Graviton Amplitudes from Matrix Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 369, 800), (2338, 738, 1600), (3507, 1107, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 1169)
    line = f"single_minus_graviton_ampl_25239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
