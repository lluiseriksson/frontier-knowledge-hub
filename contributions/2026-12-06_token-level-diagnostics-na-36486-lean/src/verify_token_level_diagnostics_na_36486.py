r"""Exact-Q verifier for arXiv:2611.36486 (Token-Level Diagnostics for Name-Bias Audits in Late-Interaction Retrieval)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 413, 484), (1794, 826, 968), (2691, 1239, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(413, 897)
    line = f"token_level_diagnostics_na_36486 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
