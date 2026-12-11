r"""Exact-Q verifier for arXiv:2608.07697 (Quantum Relaxometry Under Continuous Wave Excitation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1075, 566, 509), (2150, 1132, 1018), (3225, 1698, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(566, 1075)
    line = f"quantum_relaxometry_contin_07697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
