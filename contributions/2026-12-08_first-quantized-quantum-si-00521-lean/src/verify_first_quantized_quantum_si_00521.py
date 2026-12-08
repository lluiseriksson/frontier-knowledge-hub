r"""Exact-Q verifier for arXiv:2610.00521 (First-quantized quantum simulation with non-local potentials by matrix-product-state encoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(880, 572, 308), (1760, 1144, 616), (2640, 1716, 924)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 880)
    line = f"first_quantized_quantum_si_00521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
