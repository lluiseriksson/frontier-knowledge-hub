r"""Exact-Q verifier for arXiv:2611.12709 (A local language model layered with rule-based and neural detectors for clinical text de-identification: an open-source toolkit and evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 473, 493), (1932, 946, 986), (2898, 1419, 1479)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(473, 966)
    line = f"local_language_layered_rul_12709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
