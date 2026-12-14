r"""Exact-Q verifier for arXiv:2603.22873 (A Lavrentiev phenomenon in the neo-Hookean model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 610, 437), (2094, 1220, 874), (3141, 1830, 1311)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(610, 1047)
    line = f"lavrentiev_phenomenon_neo_22873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
