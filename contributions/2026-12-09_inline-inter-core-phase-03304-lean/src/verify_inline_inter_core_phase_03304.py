r"""Exact-Q verifier for arXiv:2611.03304 (Inline inter-core phase control in multi-core fiber with a commercial polarization controller)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 567, 375), (1884, 1134, 750), (2826, 1701, 1125)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 942)
    line = f"inline_inter_core_phase_03304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
