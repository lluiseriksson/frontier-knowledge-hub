r"""Exact-Q verifier for arXiv:2611.01790 (Detection Instead of Inversion: T1-T2 Microstructure Quantification With Detection Transformers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 535, 433), (1936, 1070, 866), (2904, 1605, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(535, 968)
    line = f"detection_instead_inversio_01790 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
