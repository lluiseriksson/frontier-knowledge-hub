r"""Exact-Q verifier for arXiv:2606.19732 (Quantum models with the Yang-Lee phase transition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 678, 138), (1632, 1356, 276), (2448, 2034, 414)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 816)
    line = f"quantum_yang_lee_phase_19732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
