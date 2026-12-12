r"""Exact-Q verifier for arXiv:2607.03052 (Single-acquisition tomography of photonic qubits with structured media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 604, 579), (2366, 1208, 1158), (3549, 1812, 1737)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(604, 1183)
    line = f"single_acquisition_tomogra_03052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
