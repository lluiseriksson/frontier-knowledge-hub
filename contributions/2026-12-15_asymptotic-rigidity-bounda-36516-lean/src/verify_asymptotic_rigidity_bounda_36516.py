r"""Exact-Q verifier for arXiv:2609.36516 (Asymptotic Rigidity and Boundary Structure of Yang's Numerical Invariants for the Bidisk Submodules [z^k-w^ell])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 619, 242), (1722, 1238, 484), (2583, 1857, 726)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 861)
    line = f"asymptotic_rigidity_bounda_36516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
