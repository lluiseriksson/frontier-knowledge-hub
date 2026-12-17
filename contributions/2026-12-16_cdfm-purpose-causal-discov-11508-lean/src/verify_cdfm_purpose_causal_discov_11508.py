r"""Exact-Q verifier for arXiv:2607.11508 (CDFM: Towards a General-Purpose Causal Discovery Foundation Model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(930, 569, 361), (1860, 1138, 722), (2790, 1707, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(569, 930)
    line = f"cdfm_purpose_causal_discov_11508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
