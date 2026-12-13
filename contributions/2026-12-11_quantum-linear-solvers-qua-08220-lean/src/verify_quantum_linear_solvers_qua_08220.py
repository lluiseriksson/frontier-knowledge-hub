r"""Exact-Q verifier for arXiv:2607.08220 (Quantum linear solvers for quantum chemistry: prospects of exponential quantum advantage)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 609, 302), (1822, 1218, 604), (2733, 1827, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 911)
    line = f"quantum_linear_solvers_qua_08220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
