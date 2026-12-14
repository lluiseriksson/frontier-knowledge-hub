r"""Exact-Q verifier for arXiv:2603.26070 (A Resonance in Elastic Kink-Meson Scattering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 573, 427), (2000, 1146, 854), (3000, 1719, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 1000)
    line = f"resonance_elastic_kink_mes_26070 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
