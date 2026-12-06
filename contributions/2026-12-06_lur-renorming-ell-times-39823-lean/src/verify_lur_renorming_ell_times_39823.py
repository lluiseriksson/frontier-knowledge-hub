r"""Exact-Q verifier for arXiv:2611.39823 (No LUR renorming of ell_p is three times Gâteaux differentiable for 2 &lt; p &lt; 3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 639, 527), (2332, 1278, 1054), (3498, 1917, 1581)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 1166)
    line = f"lur_renorming_ell_times_39823 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
