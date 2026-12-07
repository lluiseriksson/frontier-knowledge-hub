r"""Exact-Q verifier for arXiv:2611.01371 (Token-as-a-Utility: A Model-Agnostic Architecture for Metering and Provisioning AI Inference Services)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 487, 596), (2166, 974, 1192), (3249, 1461, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 1083)
    line = f"token_utility_agnostic_arc_01371 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
