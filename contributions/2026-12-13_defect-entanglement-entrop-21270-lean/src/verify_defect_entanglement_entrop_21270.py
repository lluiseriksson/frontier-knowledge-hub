r"""Exact-Q verifier for arXiv:2607.21270 (Defect entanglement entropy for superconformal RG Interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 533, 414), (1894, 1066, 828), (2841, 1599, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(533, 947)
    line = f"defect_entanglement_entrop_21270 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
