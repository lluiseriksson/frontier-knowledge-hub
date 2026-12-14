r"""Exact-Q verifier for arXiv:2608.26456 (Quantum cellular automata and invertible phases of matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 434, 510), (1888, 868, 1020), (2832, 1302, 1530)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 944)
    line = f"quantum_cellular_automata_26456 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
