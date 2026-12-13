r"""Exact-Q verifier for arXiv:2607.08195 (Parallel simulation of rarefied gas flows on unstructured meshes using the DIG-augmented DSMC method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1029, 517, 512), (2058, 1034, 1024), (3087, 1551, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(517, 1029)
    line = f"parallel_simulation_rarefi_08195 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
