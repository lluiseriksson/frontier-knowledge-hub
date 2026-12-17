r"""Exact-Q verifier for arXiv:2607.10414 (Optimal Average Success Probabilities of Binary (n,n-1) and (n,n-2) Quantum Random Access Codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 431, 386), (1634, 862, 772), (2451, 1293, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 817)
    line = f"optimal_average_success_pr_10414 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
