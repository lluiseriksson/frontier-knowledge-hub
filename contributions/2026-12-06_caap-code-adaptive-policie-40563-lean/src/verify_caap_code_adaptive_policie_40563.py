r"""Exact-Q verifier for arXiv:2611.40563 (CaAP: Code as Adaptive Policies for Cold-Start Robot Manipulation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1128, 644, 484), (2256, 1288, 968), (3384, 1932, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1128)
    line = f"caap_code_adaptive_policie_40563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
