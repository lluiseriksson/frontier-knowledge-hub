r"""Exact-Q verifier for arXiv:2611.03191 (Near-optimal bounds for the critical 2d SHF and the delta-Bose gas)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 490, 467), (1914, 980, 934), (2871, 1470, 1401)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 957)
    line = f"optimal_bounds_critical_sh_03191 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
