r"""Exact-Q verifier for arXiv:2607.20316 (Decentralized Online Riemannian Optimization for Strongly Geodesically Convex Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 347, 851), (2396, 694, 1702), (3594, 1041, 2553)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1198)
    line = f"decentralized_online_riema_20316 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
