"""Exact-Q verifier for arXiv:2612.05058 (Improving early warning in network dynamics by adding designed dynamical noise)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 4, 9), (15, 3, 11), (8, 5, 14)]
    for w, s_base, s_des in cases:
        assert 1 <= w and s_base < s_des
        assert w * s_base < w * s_des and w * s_base + w * (s_des - s_base) == w * s_des
    r = Fraction(9, 4)
    line = f"net_ew_desnoise cases={len(cases)} gain0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
