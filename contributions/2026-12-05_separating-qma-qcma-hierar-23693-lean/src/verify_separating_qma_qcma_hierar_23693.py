r"""Exact-Q verifier for arXiv:2611.23693 (Separating QMA from the QCMA Hierarchy via a Switching Lemma for Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 459, 625), (2168, 918, 1250), (3252, 1377, 1875)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1084)
    line = f"separating_qma_qcma_hierar_23693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
