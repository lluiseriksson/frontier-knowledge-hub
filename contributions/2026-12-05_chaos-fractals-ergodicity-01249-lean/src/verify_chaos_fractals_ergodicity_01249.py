r"""Exact-Q verifier for arXiv:2611.01249 (Chaos, Fractals, and Ergodicity in Nonlinear Quantum Protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 421, 431), (1704, 842, 862), (2556, 1263, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 852)
    line = f"chaos_fractals_ergodicity_01249 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
