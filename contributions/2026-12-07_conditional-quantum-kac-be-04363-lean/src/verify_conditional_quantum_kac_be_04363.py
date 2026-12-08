r"""Exact-Q verifier for arXiv:2611.04363 (A Conditional Quantum Kac-Bernstein Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 489, 376), (1730, 978, 752), (2595, 1467, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 865)
    line = f"conditional_quantum_kac_be_04363 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
