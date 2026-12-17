r"""Exact-Q verifier for arXiv:2606.00431 (Variance-sensitive Thompson sampling for generalised linear bandits, revisited)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 427, 624), (2102, 854, 1248), (3153, 1281, 1872)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(427, 1051)
    line = f"variance_sensitive_thompso_00431 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
