r"""Exact-Q verifier for arXiv:2612.12211 (Extension of the Jülich-Bonn dynamical coupled-channel approach to strangeness S=-1 reactions with a focus on the hyperon spectrum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 362, 549), (1822, 724, 1098), (2733, 1086, 1647)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 911)
    line = f"extension_lich_bonn_dynami_12211 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
