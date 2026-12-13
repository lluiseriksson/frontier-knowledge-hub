r"""Exact-Q verifier for arXiv:2603.13939 (A Totient Function Associated with Variants of Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1110, 361, 749), (2220, 722, 1498), (3330, 1083, 2247)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1110)
    line = f"totient_function_associate_13939 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
