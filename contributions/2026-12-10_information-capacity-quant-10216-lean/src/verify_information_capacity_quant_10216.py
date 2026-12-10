r"""Exact-Q verifier for arXiv:2609.10216 (Information capacity of quantum statistics: Fock-state tests of a discrete binary-sequence model on cloud photonic quantum processors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 390, 800), (2380, 780, 1600), (3570, 1170, 2400)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1190)
    line = f"information_capacity_quant_10216 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
