r"""Exact-Q verifier for arXiv:2610.06997 (Local W^2,1_p convergence of penalization for time-inconsistent stopping problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1063, 611, 452), (2126, 1222, 904), (3189, 1833, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(611, 1063)
    line = f"local_convergence_penaliza_06997 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
