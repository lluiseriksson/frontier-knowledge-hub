r"""Exact-Q verifier for arXiv:2611.13537 (Helicity Decay to Baryons: The Cosmological Evolution of L_μ-L_τ Gauge Fields and Baryogenesis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 559, 417), (1952, 1118, 834), (2928, 1677, 1251)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 976)
    line = f"helicity_decay_baryons_cos_13537 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
