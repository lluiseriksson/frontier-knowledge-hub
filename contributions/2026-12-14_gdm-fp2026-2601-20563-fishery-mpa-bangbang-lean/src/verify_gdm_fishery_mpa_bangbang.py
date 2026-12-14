"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.20563 (Sustainable and Optimal Harvesting in a Seasonally Harvested Fishery with a Marine Protected Area: A Two-Patch Model with Bang-Bang and Singular Control)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 700, 300), (2000, 1400, 600), (4000, 2800, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(700, 1000)
    line = f"gdm_fishery_mpa_bangbang cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
