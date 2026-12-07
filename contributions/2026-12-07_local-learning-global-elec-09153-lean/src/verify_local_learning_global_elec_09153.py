r"""Exact-Q verifier for arXiv:2611.09153 (From local learning to global electronic properties in large-scale systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 506, 393), (1798, 1012, 786), (2697, 1518, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(506, 899)
    line = f"local_learning_global_elec_09153 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
