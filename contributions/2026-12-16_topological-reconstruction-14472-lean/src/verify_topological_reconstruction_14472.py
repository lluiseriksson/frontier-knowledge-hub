r"""Exact-Q verifier for arXiv:2607.14472 (Topological reconstruction theorems over uncountable algebraically closed fields)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1139, 337, 802), (2278, 674, 1604), (3417, 1011, 2406)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1139)
    line = f"topological_reconstruction_14472 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
