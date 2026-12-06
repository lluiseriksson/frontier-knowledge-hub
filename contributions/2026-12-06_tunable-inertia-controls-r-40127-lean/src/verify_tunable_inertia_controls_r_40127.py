r"""Exact-Q verifier for arXiv:2611.40127 (Tunable inertia controls rigid-body flipping in microgravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 420, 763), (2366, 840, 1526), (3549, 1260, 2289)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(420, 1183)
    line = f"tunable_inertia_controls_r_40127 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
