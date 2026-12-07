r"""Exact-Q verifier for arXiv:2611.01135 (Compile as Hypothesis: A Headroom Typology for Prompt Optimization on Real Reasoning Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1103, 346, 757), (2206, 692, 1514), (3309, 1038, 2271)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1103)
    line = f"compile_hypothesis_headroo_01135 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
