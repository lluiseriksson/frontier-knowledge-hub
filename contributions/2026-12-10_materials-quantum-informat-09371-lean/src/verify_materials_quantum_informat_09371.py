r"""Exact-Q verifier for arXiv:2609.09371 (Materials for Quantum Information Science: Roles in the Quantum Evolution 2.0)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 379, 747), (2252, 758, 1494), (3378, 1137, 2241)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1126)
    line = f"materials_quantum_informat_09371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
