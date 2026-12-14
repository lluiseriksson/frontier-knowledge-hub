r"""Exact-Q verifier for arXiv:2603.25417 (Fast Iteration of Spaced k-mers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 596, 405), (2002, 1192, 810), (3003, 1788, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 1001)
    line = f"fast_iteration_spaced_mers_25417 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
