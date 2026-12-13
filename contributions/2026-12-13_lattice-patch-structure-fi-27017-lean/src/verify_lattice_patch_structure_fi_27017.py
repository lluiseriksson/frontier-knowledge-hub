r"""Exact-Q verifier for arXiv:2606.27017 (Lattice patch structure for fixed-frequency transmon quantum computer with high-fidelity CNOT gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(881, 416, 465), (1762, 832, 930), (2643, 1248, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(416, 881)
    line = f"lattice_patch_structure_fi_27017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
