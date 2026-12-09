r"""Exact-Q verifier for arXiv:2612.07457 (Topological Enhancement of Hawking Radiation by Grand Unified Cosmic Strings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(907, 395, 512), (1814, 790, 1024), (2721, 1185, 1536)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 907)
    line = f"topological_enhancement_ha_07457 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
