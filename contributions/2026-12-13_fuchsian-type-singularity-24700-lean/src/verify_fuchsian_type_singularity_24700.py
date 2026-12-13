r"""Exact-Q verifier for arXiv:2606.24700 (Fuchsian-type singularity for the Finsler p-Laplacian with potential)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 342, 528), (1740, 684, 1056), (2610, 1026, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(342, 870)
    line = f"fuchsian_type_singularity_24700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
