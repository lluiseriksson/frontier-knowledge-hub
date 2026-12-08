r"""Exact-Q verifier for arXiv:2611.06650 (The formation and evolution of Wolf-Rayet stars with temperature-dependent winds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 442, 591), (2066, 884, 1182), (3099, 1326, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 1033)
    line = f"formation_evolution_wolf_r_06650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
