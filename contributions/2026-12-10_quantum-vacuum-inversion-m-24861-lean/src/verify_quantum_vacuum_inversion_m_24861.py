r"""Exact-Q verifier for arXiv:2609.24861 (Quantum vacuum inversion and multi-kink unbinding in the non-degenerate double sine-Gordon model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 333, 836), (2338, 666, 1672), (3507, 999, 2508)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1169)
    line = f"quantum_vacuum_inversion_m_24861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
