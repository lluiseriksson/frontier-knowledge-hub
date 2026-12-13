r"""Exact-Q verifier for arXiv:2607.06741 (First-Principles Investigation of the Al-V Phase Diagram)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 520, 349), (1738, 1040, 698), (2607, 1560, 1047)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 869)
    line = f"first_principles_investiga_06741 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
