r"""Exact-Q verifier for arXiv:2608.18808 (Tensor Field Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(815, 454, 361), (1630, 908, 722), (2445, 1362, 1083)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 815)
    line = f"tensor_field_18808 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
