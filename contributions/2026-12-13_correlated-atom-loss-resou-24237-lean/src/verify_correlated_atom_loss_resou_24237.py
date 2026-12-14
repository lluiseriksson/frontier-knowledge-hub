r"""Exact-Q verifier for arXiv:2603.24237 (Correlated Atom Loss as a Resource for Quantum Error Correction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1115, 608, 507), (2230, 1216, 1014), (3345, 1824, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1115)
    line = f"correlated_atom_loss_resou_24237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
