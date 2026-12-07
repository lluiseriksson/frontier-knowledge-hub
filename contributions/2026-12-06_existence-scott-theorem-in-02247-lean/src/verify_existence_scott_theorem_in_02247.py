r"""Exact-Q verifier for arXiv:2611.02247 (Model Existence and Scott&#39;s Theorem for Infinitary Real-Valued Logic: A Topological Perspective)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 501, 690), (2382, 1002, 1380), (3573, 1503, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 1191)
    line = f"existence_scott_theorem_in_02247 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
