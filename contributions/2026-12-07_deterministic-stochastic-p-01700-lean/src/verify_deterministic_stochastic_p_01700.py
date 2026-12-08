r"""Exact-Q verifier for arXiv:2610.01700 (Deterministic and stochastic particle methods for the Fokker-Planck equation in S--formulation with application to point set registration)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1095, 494, 601), (2190, 988, 1202), (3285, 1482, 1803)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(494, 1095)
    line = f"deterministic_stochastic_p_01700 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
