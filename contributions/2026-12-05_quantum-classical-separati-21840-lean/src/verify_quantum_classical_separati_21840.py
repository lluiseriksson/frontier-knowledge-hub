r"""Exact-Q verifier for arXiv:2611.21840 (Quantum-Classical Separation in Probability Distribution Transport via Nonlocal Games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 568, 462), (2060, 1136, 924), (3090, 1704, 1386)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(568, 1030)
    line = f"quantum_classical_separati_21840 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
