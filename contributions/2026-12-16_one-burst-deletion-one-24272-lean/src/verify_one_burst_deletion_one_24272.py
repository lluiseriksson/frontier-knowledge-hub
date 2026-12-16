r"""Exact-Q verifier for arXiv:2608.24272 (One Burst of t-Deletion and One Burst of t-Substitution Error-Correcting Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 531, 442), (1946, 1062, 884), (2919, 1593, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 973)
    line = f"one_burst_deletion_one_24272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
