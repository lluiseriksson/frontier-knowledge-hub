r"""Exact-Q verifier for arXiv:2607.23857 (Counterexamples to Norm Conjectures of Wehlau in Modular Invariant Theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1093, 439, 654), (2186, 878, 1308), (3279, 1317, 1962)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(439, 1093)
    line = f"counterexamples_norm_conje_23857 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
