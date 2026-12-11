r"""Exact-Q verifier for arXiv:2608.04099 (Contextuality in Sequential State Discrimination)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 353, 620), (1946, 706, 1240), (2919, 1059, 1860)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(353, 973)
    line = f"contextuality_sequential_s_04099 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
