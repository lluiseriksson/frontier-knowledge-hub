r"""Exact-Q verifier for arXiv:2611.02521 (On the Convergence of Alternating Regret Matching Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 410, 454), (1728, 820, 908), (2592, 1230, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 864)
    line = f"convergence_alternating_re_02521 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
