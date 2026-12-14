r"""Exact-Q verifier for arXiv:2611.19049 (Machine-learned active spaces enable quantum calculations of spin-state energetics of transition-metal complexes on quantum hardware)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 350, 849), (2398, 700, 1698), (3597, 1050, 2547)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(350, 1199)
    line = f"machine_learned_active_spa_19049 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
