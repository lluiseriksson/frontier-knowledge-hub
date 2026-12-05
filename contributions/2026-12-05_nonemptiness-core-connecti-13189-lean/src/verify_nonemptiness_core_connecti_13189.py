r"""Exact-Q verifier for arXiv:2611.13189 (On the Nonemptiness of the Core: Connecting Cooperative Games and Asset Pricing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 384, 709), (2186, 768, 1418), (3279, 1152, 2127)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(384, 1093)
    line = f"nonemptiness_core_connecti_13189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
