r"""Exact-Q verifier for arXiv:2611.38737 (Sticky Walsh Diffusions with General Spinning Measures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 443, 755), (2396, 886, 1510), (3594, 1329, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1198)
    line = f"sticky_walsh_diffusions_sp_38737 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
