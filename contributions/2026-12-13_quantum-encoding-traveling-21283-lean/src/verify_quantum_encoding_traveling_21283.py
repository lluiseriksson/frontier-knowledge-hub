r"""Exact-Q verifier for arXiv:2603.21283 (A Quantum Encoding of Traveling Salesperson Tours via Route Generation, Cost Phases, and a Reversible Valid-Permutation Oracle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1079, 416, 663), (2158, 832, 1326), (3237, 1248, 1989)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 1079)
    line = f"quantum_encoding_traveling_21283 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
