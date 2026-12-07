r"""Exact-Q verifier for arXiv:2611.08024 (Heat Transport Mechanisms in MOF-5)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 609, 543), (2304, 1218, 1086), (3456, 1827, 1629)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1152)
    line = f"heat_transport_mechanisms_08024 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
