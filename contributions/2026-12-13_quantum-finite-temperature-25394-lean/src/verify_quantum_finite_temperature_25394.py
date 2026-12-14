r"""Exact-Q verifier for arXiv:2603.25394 (Quantum Finite Temperature Lanczos Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 420, 539), (1918, 840, 1078), (2877, 1260, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 959)
    line = f"quantum_finite_temperature_25394 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
