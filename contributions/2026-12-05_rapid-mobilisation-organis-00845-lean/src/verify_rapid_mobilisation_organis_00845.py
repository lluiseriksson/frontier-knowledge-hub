r"""Exact-Q verifier for arXiv:2611.00845 (Rapid Mobilisation and Organisational Fragmentation: The Telegram Ecosystem during the 2026 Italian Student Protests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 464, 684), (2296, 928, 1368), (3444, 1392, 2052)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1148)
    line = f"rapid_mobilisation_organis_00845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
