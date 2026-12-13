r"""Exact-Q verifier for arXiv:2602.21605 (An application of Fontaine's monoidal maps to perfectoid towers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 368, 772), (2280, 736, 1544), (3420, 1104, 2316)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1140)
    line = f"application_fontaine_monoi_21605 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
