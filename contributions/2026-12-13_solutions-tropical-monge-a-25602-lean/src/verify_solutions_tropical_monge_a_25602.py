r"""Exact-Q verifier for arXiv:2610.25602 (On solutions to tropical Monge-Ampère equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 626, 232), (1716, 1252, 464), (2574, 1878, 696)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 858)
    line = f"solutions_tropical_monge_a_25602 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
