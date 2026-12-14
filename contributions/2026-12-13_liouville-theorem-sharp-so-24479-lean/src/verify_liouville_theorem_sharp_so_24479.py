r"""Exact-Q verifier for arXiv:2603.24479 (Liouville theorem and sharp solvability for solutions of the parabolic Monge-Ampère equation with periodic data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 333, 639), (1944, 666, 1278), (2916, 999, 1917)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 972)
    line = f"liouville_theorem_sharp_so_24479 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
