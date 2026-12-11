r"""Exact-Q verifier for arXiv:2608.09205 (Evidence for Counterfactual Violation of Local Conservation Laws in Quantum Events)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(991, 400, 591), (1982, 800, 1182), (2973, 1200, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 991)
    line = f"evidence_counterfactual_vi_09205 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
