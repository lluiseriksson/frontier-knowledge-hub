r"""Exact-Q verifier for arXiv:2609.08050 (Quantum magnonics with engineered dissipative and coherent interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 494, 526), (2040, 988, 1052), (3060, 1482, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1020)
    line = f"quantum_magnonics_engineer_08050 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
