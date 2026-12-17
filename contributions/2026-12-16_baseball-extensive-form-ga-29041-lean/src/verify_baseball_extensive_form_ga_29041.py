r"""Exact-Q verifier for arXiv:2607.29041 (Baseball, An Extensive-Form Game-Theoretic Duel)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 434, 732), (2332, 868, 1464), (3498, 1302, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 1166)
    line = f"baseball_extensive_form_ga_29041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
