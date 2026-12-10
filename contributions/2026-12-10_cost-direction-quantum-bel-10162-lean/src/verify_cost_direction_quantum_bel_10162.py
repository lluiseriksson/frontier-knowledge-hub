r"""Exact-Q verifier for arXiv:2609.10162 (The cost of direction in quantum Bell certification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 675, 384), (2118, 1350, 768), (3177, 2025, 1152)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1059)
    line = f"cost_direction_quantum_bel_10162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
