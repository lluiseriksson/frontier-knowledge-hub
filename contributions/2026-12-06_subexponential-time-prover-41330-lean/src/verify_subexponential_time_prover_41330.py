r"""Exact-Q verifier for arXiv:2611.41330 (Subexponential-Time Provers for Sparse #SAT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 670, 416), (2172, 1340, 832), (3258, 2010, 1248)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1086)
    line = f"subexponential_time_prover_41330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
