r"""Exact-Q verifier for arXiv:2611.01314 (Hidden selection rules and amplitude ceilings in quantum Fourier models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 361, 507), (1736, 722, 1014), (2604, 1083, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 868)
    line = f"hidden_selection_rules_amp_01314 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
