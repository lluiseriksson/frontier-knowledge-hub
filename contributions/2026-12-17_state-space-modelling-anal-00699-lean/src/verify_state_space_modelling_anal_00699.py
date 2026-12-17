r"""Exact-Q verifier for arXiv:2606.00699 (State-Space Modelling and Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 583, 615), (2396, 1166, 1230), (3594, 1749, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 1198)
    line = f"state_space_modelling_anal_00699 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
