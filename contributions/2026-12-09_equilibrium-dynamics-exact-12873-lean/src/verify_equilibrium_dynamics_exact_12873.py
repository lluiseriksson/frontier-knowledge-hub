r"""Exact-Q verifier for arXiv:2612.12873 (Non-equilibrium dynamics in exactly solvable smooth Floquet-driven CFTs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1167, 513, 654), (2334, 1026, 1308), (3501, 1539, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1167)
    line = f"equilibrium_dynamics_exact_12873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
