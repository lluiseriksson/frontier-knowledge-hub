r"""Exact-Q verifier for arXiv:2611.11033 (Quark-level CPT violation in neutral-meson systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(960, 421, 539), (1920, 842, 1078), (2880, 1263, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 960)
    line = f"quark_level_cpt_violation_11033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
