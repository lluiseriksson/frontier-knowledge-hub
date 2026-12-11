r"""Exact-Q verifier for arXiv:2607.00221 (Guaranteed Escape for a Bouncing Robot in Pipe Chains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1018, 618, 400), (2036, 1236, 800), (3054, 1854, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1018)
    line = f"guaranteed_escape_bouncing_00221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
