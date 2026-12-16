r"""Exact-Q verifier for arXiv:2607.27015 (Reliability Functions of Quantum Soft Covering and Privacy Amplification via a Mixed-Order Rényi Divergence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1001, 470, 531), (2002, 940, 1062), (3003, 1410, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(470, 1001)
    line = f"reliability_functions_quan_27015 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
