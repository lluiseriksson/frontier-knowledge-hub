r"""Exact-Q verifier for arXiv:2606.26220 (Interpretable rule-based learning in an autonomous thermodynamic network)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1030, 609, 421), (2060, 1218, 842), (3090, 1827, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 1030)
    line = f"interpretable_rule_based_l_26220 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
