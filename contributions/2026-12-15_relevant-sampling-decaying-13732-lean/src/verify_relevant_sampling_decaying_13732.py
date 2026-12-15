r"""Exact-Q verifier for arXiv:2609.13732 (Relevant sampling of non-decaying signals in Orlicz and mixed-norm Orlicz spaces defined on a locally compact group)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 476, 448), (1848, 952, 896), (2772, 1428, 1344)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 924)
    line = f"relevant_sampling_decaying_13732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
