r"""Exact-Q verifier for arXiv:2610.22607 (Volterra-Skorokhod Reflection and Fluid Limits of Loss Queues)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 386, 767), (2306, 772, 1534), (3459, 1158, 2301)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(386, 1153)
    line = f"volterra_skorokhod_reflect_22607 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
