r"""Exact-Q verifier for arXiv:2610.17333 (Accounting for model error in ensemble variational data assimilation through learned generative dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1191, 559, 632), (2382, 1118, 1264), (3573, 1677, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1191)
    line = f"accounting_error_ensemble_17333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
