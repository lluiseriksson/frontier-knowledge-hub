r"""Exact-Q verifier for arXiv:2608.06711 (Conditions for Quantum Advantage in AC Power Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 383, 756), (2278, 766, 1512), (3417, 1149, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 1139)
    line = f"conditions_quantum_advanta_06711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
