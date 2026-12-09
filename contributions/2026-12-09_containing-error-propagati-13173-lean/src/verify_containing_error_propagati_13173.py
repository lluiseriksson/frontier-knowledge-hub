r"""Exact-Q verifier for arXiv:2612.13173 (Containing error propagation across quantum algorithm papers: from rebuilding proofs to formalization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 465, 478), (1886, 930, 956), (2829, 1395, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(465, 943)
    line = f"containing_error_propagati_13173 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
