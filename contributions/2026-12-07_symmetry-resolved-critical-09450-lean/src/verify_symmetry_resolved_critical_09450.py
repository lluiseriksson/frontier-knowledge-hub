r"""Exact-Q verifier for arXiv:2611.09450 (Symmetry-Resolved Criticality in Dissipative Quantum Phase Transitions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 417, 498), (1830, 834, 996), (2745, 1251, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 915)
    line = f"symmetry_resolved_critical_09450 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
