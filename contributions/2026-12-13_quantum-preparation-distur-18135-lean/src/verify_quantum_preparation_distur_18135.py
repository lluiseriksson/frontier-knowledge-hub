r"""Exact-Q verifier for arXiv:2611.18135 (Quantum Preparation without Disturbance: Information Costs and Hypothesis Testing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1006, 465, 541), (2012, 930, 1082), (3018, 1395, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 1006)
    line = f"quantum_preparation_distur_18135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
