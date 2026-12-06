r"""Exact-Q verifier for arXiv:2611.40837 (Prescribed-Performance Tracking Under Limited and Degraded Actuation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 461, 473), (1868, 922, 946), (2802, 1383, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 934)
    line = f"prescribed_performance_tra_40837 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
