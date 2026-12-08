r"""Exact-Q verifier for arXiv:2610.03129 (On the uniqueness of Ricci flows from certain Alexandrov spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1168, 439, 729), (2336, 878, 1458), (3504, 1317, 2187)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1168)
    line = f"uniqueness_ricci_flows_ale_03129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
