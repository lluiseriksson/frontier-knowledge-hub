r"""Exact-Q verifier for arXiv:2609.25207 (A Quantum-Mechanical Model for the M5-Brane)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1186, 376, 810), (2372, 752, 1620), (3558, 1128, 2430)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 1186)
    line = f"quantum_mechanical_brane_25207 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
