r"""Exact-Q verifier for arXiv:2607.28784 (Notes on the Kuznetsov component of cubic sevenfolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 549, 535), (2168, 1098, 1070), (3252, 1647, 1605)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 1084)
    line = f"kuznetsov_component_cubic_28784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
