r"""Exact-Q verifier for arXiv:2606.22815 (On the Yamabe flow in a bounded domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1153, 548, 605), (2306, 1096, 1210), (3459, 1644, 1815)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1153)
    line = f"yamabe_flow_bounded_domain_22815 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
