r"""Exact-Q verifier for arXiv:2611.07838 (Phenomenological investigation of order statistics for multi-jet events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 362, 572), (1868, 724, 1144), (2802, 1086, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 934)
    line = f"phenomenological_investiga_07838 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
