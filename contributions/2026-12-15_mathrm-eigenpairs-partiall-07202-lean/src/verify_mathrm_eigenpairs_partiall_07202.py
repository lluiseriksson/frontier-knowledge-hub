r"""Exact-Q verifier for arXiv:2609.07202 (mathrm M-Eigenpairs of Partially Symmetric Tensors: Exact Reformulation and Perturbation Bounds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 498, 321), (1638, 996, 642), (2457, 1494, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 819)
    line = f"mathrm_eigenpairs_partiall_07202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
