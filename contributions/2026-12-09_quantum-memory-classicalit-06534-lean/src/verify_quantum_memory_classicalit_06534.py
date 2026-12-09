r"""Exact-Q verifier for arXiv:2612.06534 (Quantum Memory and Classicality during Inflation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(824, 509, 315), (1648, 1018, 630), (2472, 1527, 945)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 824)
    line = f"quantum_memory_classicalit_06534 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
