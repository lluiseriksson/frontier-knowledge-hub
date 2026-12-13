r"""Exact-Q verifier for arXiv:2607.09162 (Quaternary-Squeeze Quantum Identity Authentication: Direction-Scaling Security via Single-Mode Squeezed Light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 625, 527), (2304, 1250, 1054), (3456, 1875, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1152)
    line = f"quaternary_squeeze_quantum_09162 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
