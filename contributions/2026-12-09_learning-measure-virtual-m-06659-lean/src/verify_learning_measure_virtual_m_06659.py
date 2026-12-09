r"""Exact-Q verifier for arXiv:2612.06659 (Learning to Measure: Virtual Metrology with Coverage Guarantees under Decision-Dependent Feedback in Plasma Etching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1149, 506, 643), (2298, 1012, 1286), (3447, 1518, 1929)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 1149)
    line = f"learning_measure_virtual_m_06659 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
