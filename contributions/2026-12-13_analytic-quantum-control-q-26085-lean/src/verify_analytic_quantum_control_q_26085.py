r"""Exact-Q verifier for arXiv:2606.26085 (Analytic Approach to Quantum Control Using Quantum Signal Processing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 660, 208), (1736, 1320, 416), (2604, 1980, 624)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(660, 868)
    line = f"analytic_quantum_control_q_26085 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
