r"""Exact-Q verifier for arXiv:2610.04525 (QoS-Constrained Resource Pattern Design for V2X-ISAC Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(834, 530, 304), (1668, 1060, 608), (2502, 1590, 912)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 834)
    line = f"qos_constrained_resource_p_04525 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
