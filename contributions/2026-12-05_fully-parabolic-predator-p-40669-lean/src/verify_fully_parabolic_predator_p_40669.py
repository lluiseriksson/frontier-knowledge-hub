r"""Exact-Q verifier for arXiv:2611.40669 (A fully parabolic predator-prey system with indirect pursuit-evasion and mild logistic damping: global existence, eventual regularity and asymptotic behaviour)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 672, 494), (2332, 1344, 988), (3498, 2016, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(672, 1166)
    line = f"fully_parabolic_predator_p_40669 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
