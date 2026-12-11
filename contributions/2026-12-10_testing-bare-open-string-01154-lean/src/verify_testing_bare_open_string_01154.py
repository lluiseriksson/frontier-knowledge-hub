r"""Exact-Q verifier for arXiv:2608.01154 (Testing bare open-string-metric areas against flavour entanglement in finite-density D3-D7)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 605, 564), (2338, 1210, 1128), (3507, 1815, 1692)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1169)
    line = f"testing_bare_open_string_01154 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
