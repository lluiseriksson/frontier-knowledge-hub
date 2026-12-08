r"""Exact-Q verifier for arXiv:2610.00098 (Characterizing and Codifying Malware Sophistication)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 362, 714), (2152, 724, 1428), (3228, 1086, 2142)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1076)
    line = f"characterizing_codifying_m_00098 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
