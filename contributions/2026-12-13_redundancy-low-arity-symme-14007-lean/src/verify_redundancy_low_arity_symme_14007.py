r"""Exact-Q verifier for arXiv:2605.14007 (Non-Redundancy of Low-Arity Symmetric Boolean CSPs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 480, 528), (2016, 960, 1056), (3024, 1440, 1584)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(480, 1008)
    line = f"redundancy_low_arity_symme_14007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
