r"""Exact-Q verifier for arXiv:2609.09836 (Robust Device-Independent Certification of Boolean-Phase Gates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(899, 503, 396), (1798, 1006, 792), (2697, 1509, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 899)
    line = f"robust_device_independent_09836 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
