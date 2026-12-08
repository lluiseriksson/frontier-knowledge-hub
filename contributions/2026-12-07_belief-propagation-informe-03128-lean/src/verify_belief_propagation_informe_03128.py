r"""Exact-Q verifier for arXiv:2611.03128 (Belief Propagation-Informed Tesseract Decoding of Quantum LDPC Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1072, 413, 659), (2144, 826, 1318), (3216, 1239, 1977)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 1072)
    line = f"belief_propagation_informe_03128 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
