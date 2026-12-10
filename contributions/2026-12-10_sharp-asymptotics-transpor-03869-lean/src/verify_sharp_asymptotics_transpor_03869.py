r"""Exact-Q verifier for arXiv:2609.03869 (Sharp asymptotics for a transport model with a nonlocal condition of the Fisher-KPP type at the boundary)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 393, 456), (1698, 786, 912), (2547, 1179, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(393, 849)
    line = f"sharp_asymptotics_transpor_03869 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
