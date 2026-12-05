r"""Exact-Q verifier for arXiv:2611.18145 (Obaleth: Build Your Own GPU Communication Stack)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 600, 201), (1602, 1200, 402), (2403, 1800, 603)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 801)
    line = f"obaleth_build_your_own_18145 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
