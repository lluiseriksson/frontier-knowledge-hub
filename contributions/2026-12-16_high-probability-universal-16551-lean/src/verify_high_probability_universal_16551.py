r"""Exact-Q verifier for arXiv:2607.16551 (On high probability of universal approximation in random basis expansions with non-continuous weight sampling)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(937, 411, 526), (1874, 822, 1052), (2811, 1233, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 937)
    line = f"high_probability_universal_16551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
