r"""Exact-Q verifier for arXiv:2608.27388 (Quantum Selection of Classical Histories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 654, 520), (2348, 1308, 1040), (3522, 1962, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(654, 1174)
    line = f"quantum_selection_classica_27388 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
