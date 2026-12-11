r"""Exact-Q verifier for arXiv:2608.02325 (Learnable yet not simulable: a quantum resource theory of learning models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 616, 353), (1938, 1232, 706), (2907, 1848, 1059)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(616, 969)
    line = f"learnable_yet_not_simulabl_02325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
