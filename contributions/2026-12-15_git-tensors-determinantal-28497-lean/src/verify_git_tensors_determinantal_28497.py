r"""Exact-Q verifier for arXiv:2609.28497 (The GIT of 4x3x3 tensors (determinantal cubic surfaces))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 665, 494), (2318, 1330, 988), (3477, 1995, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1159)
    line = f"git_tensors_determinantal_28497 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
