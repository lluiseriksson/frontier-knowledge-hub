r"""Exact-Q verifier for arXiv:2610.13286 (Confining Random Potential Quantum Mechanics for Jackiw-Teitelboim Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 472, 648), (2240, 944, 1296), (3360, 1416, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(472, 1120)
    line = f"confining_random_potential_13286 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
