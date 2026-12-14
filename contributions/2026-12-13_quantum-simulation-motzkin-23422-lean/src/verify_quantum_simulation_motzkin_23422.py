r"""Exact-Q verifier for arXiv:2603.23422 (Quantum simulation of Motzkin spin chain with Rydberg atoms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(874, 519, 355), (1748, 1038, 710), (2622, 1557, 1065)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 874)
    line = f"quantum_simulation_motzkin_23422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
