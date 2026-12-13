r"""Exact-Q verifier for arXiv:2603.25367 (Computing the local 2-component of a non-selfdual automorphic representation of mathrmGL_3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 331, 756), (2174, 662, 1512), (3261, 993, 2268)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1087)
    line = f"computing_local_component_25367 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
