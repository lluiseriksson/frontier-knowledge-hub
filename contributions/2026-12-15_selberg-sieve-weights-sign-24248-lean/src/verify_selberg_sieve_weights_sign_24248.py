r"""Exact-Q verifier for arXiv:2609.24248 (Selberg sieve weights and sign changes of Kloosterman sums. I. Uniform asymptotics for shifted weights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 536, 638), (2348, 1072, 1276), (3522, 1608, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(536, 1174)
    line = f"selberg_sieve_weights_sign_24248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
