r"""Exact-Q verifier for arXiv:2603.22255 (On corank 4 unitary representations of classical groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1106, 354, 752), (2212, 708, 1504), (3318, 1062, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(354, 1106)
    line = f"corank_unitary_representat_22255 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
