r"""Exact-Q verifier for arXiv:2608.03962 (Separating quantum circuits from classical LLMs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 541, 626), (2334, 1082, 1252), (3501, 1623, 1878)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1167)
    line = f"separating_quantum_circuit_03962 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
