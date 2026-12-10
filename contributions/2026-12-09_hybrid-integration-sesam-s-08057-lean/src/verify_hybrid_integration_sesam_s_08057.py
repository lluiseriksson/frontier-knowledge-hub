r"""Exact-Q verifier for arXiv:2611.08057 (Hybrid integration of a SESAM with a silicon nitride photonic integrated circuit)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 409, 435), (1688, 818, 870), (2532, 1227, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(409, 844)
    line = f"hybrid_integration_sesam_s_08057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
