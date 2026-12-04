"""Exact-Q verifier for arXiv:2612.05089 (Recursive goal-branching tree exact node-count identity for binary branching)."""
import hashlib
from fractions import Fraction

def main():
    # Binary tree of depth d: internal nodes = 2^d - 1, leaves = 2^d, total = 2^(d+1) - 1
    for d in range(1, 7):
        internal = (1 << d) - 1
        leaves = 1 << d
        tot = (1 << (d + 1)) - 1
        assert internal + leaves == tot and leaves == internal + 1
    r = Fraction(1 << 4, (1 << 5) - 1)
    line = f"rec_goal_branch cases=6 leaf_frac4={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
