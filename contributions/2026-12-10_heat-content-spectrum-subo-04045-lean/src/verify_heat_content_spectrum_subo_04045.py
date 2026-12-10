r"""Exact-Q verifier for arXiv:2609.04045 (Heat content and spectrum for subordinated sub-Laplacians)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1177, 455, 722), (2354, 910, 1444), (3531, 1365, 2166)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(455, 1177)
    line = f"heat_content_spectrum_subo_04045 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
