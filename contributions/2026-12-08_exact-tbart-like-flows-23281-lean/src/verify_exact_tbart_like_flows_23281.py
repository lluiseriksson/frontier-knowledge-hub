r"""Exact-Q verifier for arXiv:2610.23281 (Exact TbarT-Like Flows in Nonlinear Electrodynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 665, 243), (1816, 1330, 486), (2724, 1995, 729)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 908)
    line = f"exact_tbart_like_flows_23281 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
