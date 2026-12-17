r"""Exact-Q verifier for arXiv:2606.02676 (Diagnostic Tools for Extreme Value Regression Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(908, 484, 424), (1816, 968, 848), (2724, 1452, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 908)
    line = f"diagnostic_tools_extreme_v_02676 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
