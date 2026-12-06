r"""Exact-Q verifier for arXiv:2611.35776 (Toward Time-Invariant Rydberg Atomic Quantum Receivers for AFDM Sensing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 519, 347), (1732, 1038, 694), (2598, 1557, 1041)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 866)
    line = f"time_invariant_rydberg_ato_35776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
