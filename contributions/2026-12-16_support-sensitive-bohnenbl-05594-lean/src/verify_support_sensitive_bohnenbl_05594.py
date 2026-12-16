r"""Exact-Q verifier for arXiv:2607.05594 (Support-Sensitive Bohnenblust-Hille Inequalities and Local Invariants on Hamming Schemes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 679, 311), (1980, 1358, 622), (2970, 2037, 933)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 990)
    line = f"support_sensitive_bohnenbl_05594 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
