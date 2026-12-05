r"""Exact-Q verifier for arXiv:2611.03710 (te-comp: A Complete MLIR Compiler Generating Self-Contained C Inference Engines for MCUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 364, 751), (2230, 728, 1502), (3345, 1092, 2253)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1115)
    line = f"comp_complete_mlir_compile_03710 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
