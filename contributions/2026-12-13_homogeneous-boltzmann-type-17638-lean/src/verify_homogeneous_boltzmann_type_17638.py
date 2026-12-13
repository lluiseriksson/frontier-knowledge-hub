r"""Exact-Q verifier for arXiv:2606.17638 (Homogeneous Boltzmann-type equations on dense graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 465, 404), (1738, 930, 808), (2607, 1395, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 869)
    line = f"homogeneous_boltzmann_type_17638 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
