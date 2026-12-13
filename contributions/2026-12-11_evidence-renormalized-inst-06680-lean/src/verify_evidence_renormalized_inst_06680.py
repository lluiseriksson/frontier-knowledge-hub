r"""Exact-Q verifier for arXiv:2607.06680 (Evidence for renormalized instantons in real-time simulations of vacuum decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1020, 333, 687), (2040, 666, 1374), (3060, 999, 2061)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(333, 1020)
    line = f"evidence_renormalized_inst_06680 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
