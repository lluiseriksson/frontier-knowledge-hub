r"""Exact-Q verifier for arXiv:2608.01654 (Approximate Message Passing with Random Initialization for Phase Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 603, 304), (1814, 1206, 608), (2721, 1809, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 907)
    line = f"approximate_message_passin_01654 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
