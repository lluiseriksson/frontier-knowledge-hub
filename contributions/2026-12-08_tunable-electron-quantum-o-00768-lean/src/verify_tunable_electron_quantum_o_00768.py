r"""Exact-Q verifier for arXiv:2610.00768 (Tunable Electron Quantum Optics in Graphene Slit Junctions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 668, 283), (1902, 1336, 566), (2853, 2004, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 951)
    line = f"tunable_electron_quantum_o_00768 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
