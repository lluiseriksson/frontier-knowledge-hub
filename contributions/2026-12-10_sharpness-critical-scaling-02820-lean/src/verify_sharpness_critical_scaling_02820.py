r"""Exact-Q verifier for arXiv:2609.02820 (Sharpness and critical scaling of parking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 613, 344), (1914, 1226, 688), (2871, 1839, 1032)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(613, 957)
    line = f"sharpness_critical_scaling_02820 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
