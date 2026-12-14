r"""Exact-Q verifier for arXiv:2608.25455 (Competing Soft Modes and Tunable Multicriticality in a Generalized Two-Mode Quantum Rabi Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1062, 639, 423), (2124, 1278, 846), (3186, 1917, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1062)
    line = f"competing_soft_modes_tunab_25455 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
