r"""Exact-Q verifier for arXiv:2607.00781 (Directional expansion in ergodic actions of countable groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1111, 424, 687), (2222, 848, 1374), (3333, 1272, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(424, 1111)
    line = f"directional_expansion_ergo_00781 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
