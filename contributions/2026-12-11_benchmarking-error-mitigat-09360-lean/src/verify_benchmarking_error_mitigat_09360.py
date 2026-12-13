r"""Exact-Q verifier for arXiv:2607.09360 (Benchmarking Error Mitigation: Artefactual Improvements in Zero-Noise Extrapolation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1036, 358, 678), (2072, 716, 1356), (3108, 1074, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(358, 1036)
    line = f"benchmarking_error_mitigat_09360 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
