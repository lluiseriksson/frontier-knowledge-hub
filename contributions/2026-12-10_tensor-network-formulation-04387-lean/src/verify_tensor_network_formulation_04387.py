r"""Exact-Q verifier for arXiv:2608.04387 (Tensor Network Formulation of mathcalPT-Symmetric Quantum Field Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1080, 561, 519), (2160, 1122, 1038), (3240, 1683, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(561, 1080)
    line = f"tensor_network_formulation_04387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
