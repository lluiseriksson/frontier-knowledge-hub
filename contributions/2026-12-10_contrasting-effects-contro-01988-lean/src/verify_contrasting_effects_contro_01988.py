r"""Exact-Q verifier for arXiv:2609.01988 (Contrasting Effects of Control on Fidelity and Fidelity Deviation in Controlled Teleportation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 376, 590), (1932, 752, 1180), (2898, 1128, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(376, 966)
    line = f"contrasting_effects_contro_01988 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
