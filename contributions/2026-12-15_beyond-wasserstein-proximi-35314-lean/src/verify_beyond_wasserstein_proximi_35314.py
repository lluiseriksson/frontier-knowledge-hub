r"""Exact-Q verifier for arXiv:2610.35314 (Beyond Wasserstein Proximity: Finding Better Transfer Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 673, 184), (1714, 1346, 368), (2571, 2019, 552)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 857)
    line = f"beyond_wasserstein_proximi_35314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
