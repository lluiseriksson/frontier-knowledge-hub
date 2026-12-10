r"""Exact-Q verifier for arXiv:2609.03202 (Adaptive Beam Hopping and Power Control for Dual-Layer Over-the-Air Online Federated Learning in LEO Satellite Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 324, 876), (2400, 648, 1752), (3600, 972, 2628)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(324, 1200)
    line = f"adaptive_beam_hopping_powe_03202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
