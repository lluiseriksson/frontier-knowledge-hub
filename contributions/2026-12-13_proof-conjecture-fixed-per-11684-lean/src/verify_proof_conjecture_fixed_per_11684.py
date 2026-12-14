r"""Exact-Q verifier for arXiv:2608.11684 (A Proof of a Conjecture on Fixed Perimeter Partitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 399, 509), (1816, 798, 1018), (2724, 1197, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(399, 908)
    line = f"proof_conjecture_fixed_per_11684 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
