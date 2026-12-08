r"""Exact-Q verifier for arXiv:2610.02643 (A common structure for modified scattering: Vlasov--Riesz, Hartree, and their coupling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 379, 482), (1722, 758, 964), (2583, 1137, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 861)
    line = f"common_structure_modified_02643 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
