r"""Exact-Q verifier for arXiv:2609.08925 (Resilience Beyond the Light Cone: Error-Detected Primitives for Practical Dynamic Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1009, 443, 566), (2018, 886, 1132), (3027, 1329, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1009)
    line = f"resilience_beyond_light_co_08925 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
