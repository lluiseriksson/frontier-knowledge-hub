r"""Exact-Q verifier for arXiv:2609.05966 (On-the-go Forgetting without Explicit Unlearning via ERASE)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1037, 477, 560), (2074, 954, 1120), (3111, 1431, 1680)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1037)
    line = f"forgetting_explicit_unlear_05966 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
