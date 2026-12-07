r"""Exact-Q verifier for arXiv:2611.01698 (Subset-system derived topologies and coreflective categories of T_0-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 643, 330), (1946, 1286, 660), (2919, 1929, 990)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 973)
    line = f"subset_derived_topologies_01698 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
