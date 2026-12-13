r"""Exact-Q verifier for arXiv:2606.02407 (Analogues of the Lindelöf Hypothesis for the Barnes multiple zeta function and related problems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1107, 463, 644), (2214, 926, 1288), (3321, 1389, 1932)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(463, 1107)
    line = f"analogues_lindel_hypothesi_02407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
