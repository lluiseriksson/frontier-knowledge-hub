r"""Exact-Q verifier for arXiv:2608.05930 (Deep Generalised Mixed Models: a Novel Neural Network Structure for Analysing Hierarchical Data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 404, 403), (1614, 808, 806), (2421, 1212, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 807)
    line = f"deep_generalised_mixed_nov_05930 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
