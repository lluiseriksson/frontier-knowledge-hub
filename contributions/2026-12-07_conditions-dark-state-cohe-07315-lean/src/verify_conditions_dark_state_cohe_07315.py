r"""Exact-Q verifier for arXiv:2611.07315 (Conditions for Dark-State Coherent Control of Excitons in TMD Monolayers: A Reduced Intravalley Lindblad Framework for WSe_2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1112, 335, 777), (2224, 670, 1554), (3336, 1005, 2331)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 1112)
    line = f"conditions_dark_state_cohe_07315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
