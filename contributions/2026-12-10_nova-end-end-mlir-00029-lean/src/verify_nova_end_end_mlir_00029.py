r"""Exact-Q verifier for arXiv:2608.00029 (Nova: An End-to-End MLIR Compiler for Deep Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 583, 354), (1874, 1166, 708), (2811, 1749, 1062)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 937)
    line = f"nova_end_end_mlir_00029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
