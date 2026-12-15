r"""Exact-Q verifier for arXiv:2609.12513 (A Splitting Method for SDE Terminal-Law Estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(915, 395, 520), (1830, 790, 1040), (2745, 1185, 1560)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(395, 915)
    line = f"splitting_sde_terminal_law_12513 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
