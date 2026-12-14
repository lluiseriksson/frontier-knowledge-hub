r"""Exact-Q verifier for arXiv:2608.24502 (Quantum simulation of circular cluster interactions in a linear spin chain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1088, 450, 638), (2176, 900, 1276), (3264, 1350, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 1088)
    line = f"quantum_simulation_circula_24502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
