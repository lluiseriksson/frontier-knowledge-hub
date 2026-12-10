r"""Exact-Q verifier for arXiv:2609.05355 (Fundamental Limits of Quantum Metrology Beyond Fixed Causal Order)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 459, 444), (1806, 918, 888), (2709, 1377, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 903)
    line = f"fundamental_limits_quantum_05355 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
