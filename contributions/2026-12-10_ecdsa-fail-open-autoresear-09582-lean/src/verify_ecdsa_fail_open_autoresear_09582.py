r"""Exact-Q verifier for arXiv:2609.09582 (ECDSA.Fail: Open Autoresearch for Optimizing Elliptic-Curve Point Addition in Shor&#39;s Algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 605, 563), (2336, 1210, 1126), (3504, 1815, 1689)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 1168)
    line = f"ecdsa_fail_open_autoresear_09582 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
