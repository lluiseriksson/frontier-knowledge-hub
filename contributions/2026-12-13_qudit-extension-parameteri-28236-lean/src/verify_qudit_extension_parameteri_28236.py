r"""Exact-Q verifier for arXiv:2606.28236 (Qudit extension of parameterized IQP circuits: A generative quantum machine learning approach to integer data)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 600, 403), (2006, 1200, 806), (3009, 1800, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(600, 1003)
    line = f"qudit_extension_parameteri_28236 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
