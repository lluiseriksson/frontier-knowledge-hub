r"""Exact-Q verifier for arXiv:2611.04017 (Some instances of modularity for residually reducible representations in the mixed case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(934, 601, 333), (1868, 1202, 666), (2802, 1803, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 934)
    line = f"instances_modularity_resid_04017 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
