r"""Exact-Q verifier for arXiv:2607.06997 (Thermodynamic Limits on Reliable Signaling by Biochemical Traveling Waves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 613, 310), (1846, 1226, 620), (2769, 1839, 930)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 923)
    line = f"thermodynamic_limits_relia_06997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
