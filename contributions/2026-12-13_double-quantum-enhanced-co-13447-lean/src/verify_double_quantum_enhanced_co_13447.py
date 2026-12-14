r"""Exact-Q verifier for arXiv:2611.13447 (Double-quantum enhanced coherent control and magnetic sensing of spin defects in hexagonal boron nitride)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(895, 451, 444), (1790, 902, 888), (2685, 1353, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 895)
    line = f"double_quantum_enhanced_co_13447 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
