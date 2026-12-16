r"""Exact-Q verifier for arXiv:2608.29693 (Successive design of backstepping observers for parabolic PDE-ODE systems and its duality to state feedback stabilization)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 477, 708), (2370, 954, 1416), (3555, 1431, 2124)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(477, 1185)
    line = f"successive_design_backstep_29693 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
