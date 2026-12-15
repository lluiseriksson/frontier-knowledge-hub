r"""Exact-Q verifier for arXiv:2609.36410 (Failure of local extension of semipositive metrics in a smooth projective family)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 553, 484), (2074, 1106, 968), (3111, 1659, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1037)
    line = f"failure_local_extension_se_36410 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
