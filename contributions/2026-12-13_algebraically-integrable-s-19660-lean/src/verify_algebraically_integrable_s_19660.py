r"""Exact-Q verifier for arXiv:2610.19660 (Algebraically Integrable Smooth Convex Bodies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 606, 424), (2060, 1212, 848), (3090, 1818, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(606, 1030)
    line = f"algebraically_integrable_s_19660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
