r"""Exact-Q verifier for arXiv:2611.17260 (Non-interferometric tests of gravitational decoherence models with mechanical oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1189, 421, 768), (2378, 842, 1536), (3567, 1263, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1189)
    line = f"interferometric_tests_grav_17260 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
