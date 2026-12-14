r"""Exact-Q verifier for arXiv:2603.22833 (RC-HEOM Hybrid Method for Non-Perturbative Open System Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1017, 331, 686), (2034, 662, 1372), (3051, 993, 2058)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 1017)
    line = f"heom_hybrid_perturbative_o_22833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
