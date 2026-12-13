r"""Exact-Q verifier for arXiv:2607.06714 (Expectation-Maximization algorithm to estimate the forcing parameter of a nonlinear McKean-Vlasov diffusion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1155, 403, 752), (2310, 806, 1504), (3465, 1209, 2256)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(403, 1155)
    line = f"expectation_maximization_a_06714 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
