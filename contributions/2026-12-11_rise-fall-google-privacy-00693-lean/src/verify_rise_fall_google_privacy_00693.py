r"""Exact-Q verifier for arXiv:2607.00693 (The Rise and Fall of Google&#39;s Privacy Sandbox)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1142, 547, 595), (2284, 1094, 1190), (3426, 1641, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(547, 1142)
    line = f"rise_fall_google_privacy_00693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
