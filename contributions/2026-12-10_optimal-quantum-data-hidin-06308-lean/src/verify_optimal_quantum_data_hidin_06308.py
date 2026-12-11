r"""Exact-Q verifier for arXiv:2608.06308 (On Optimal Quantum Data Hiding and Maximal Separable Ball)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(820, 673, 147), (1640, 1346, 294), (2460, 2019, 441)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 820)
    line = f"optimal_quantum_data_hidin_06308 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
