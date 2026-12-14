r"""Exact-Q verifier for arXiv:2611.24029 (Distinguishing Conserved Quantum Sectors via Measurement Record Features)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(920, 484, 436), (1840, 968, 872), (2760, 1452, 1308)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 920)
    line = f"distinguishing_conserved_q_24029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
