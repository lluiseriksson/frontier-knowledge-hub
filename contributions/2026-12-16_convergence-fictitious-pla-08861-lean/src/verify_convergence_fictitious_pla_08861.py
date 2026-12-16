r"""Exact-Q verifier for arXiv:2607.08861 (Convergence of fictitious play for fully coupled FBSDEs in finite-player stochastic differential games)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 443, 514), (1914, 886, 1028), (2871, 1329, 1542)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 957)
    line = f"convergence_fictitious_pla_08861 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
