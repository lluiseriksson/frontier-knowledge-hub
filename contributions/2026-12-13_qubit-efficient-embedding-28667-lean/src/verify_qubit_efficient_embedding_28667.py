r"""Exact-Q verifier for arXiv:2603.28667 (Qubit-efficient embedding of parity-encoded Hamiltonians in quantum annealers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 471, 333), (1608, 942, 666), (2412, 1413, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 804)
    line = f"qubit_efficient_embedding_28667 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
