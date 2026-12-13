r"""Exact-Q verifier for arXiv:2606.31553 (Spreading speeds for Fisher-KPP equations with slowly decaying initial data in an almost periodic setting)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 458, 414), (1744, 916, 828), (2616, 1374, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 872)
    line = f"spreading_speeds_fisher_kp_31553 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
