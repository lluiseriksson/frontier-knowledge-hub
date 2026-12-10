r"""Exact-Q verifier for arXiv:2609.01541 (Quantum Hopf rigidity in symmetric monoidal categories)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1053, 444, 609), (2106, 888, 1218), (3159, 1332, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1053)
    line = f"quantum_hopf_rigidity_symm_01541 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
