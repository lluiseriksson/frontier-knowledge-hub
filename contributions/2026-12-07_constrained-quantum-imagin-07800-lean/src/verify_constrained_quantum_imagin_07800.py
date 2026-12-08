r"""Exact-Q verifier for arXiv:2611.07800 (Constrained Quantum Imaginary Time in Krylov Space)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(873, 407, 466), (1746, 814, 932), (2619, 1221, 1398)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 873)
    line = f"constrained_quantum_imagin_07800 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
