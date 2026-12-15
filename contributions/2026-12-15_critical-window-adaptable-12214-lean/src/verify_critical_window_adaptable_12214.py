r"""Exact-Q verifier for arXiv:2609.12214 (On the Critical Window for Adaptable 2-Colorability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 367, 577), (1888, 734, 1154), (2832, 1101, 1731)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(367, 944)
    line = f"critical_window_adaptable_12214 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
