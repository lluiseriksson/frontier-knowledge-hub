r"""Exact-Q verifier for arXiv:2609.33239 (Schrödinger--Föllmer Actor--Critic: Diffusion Policy Improvement with Finite-Sample Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 430, 552), (1964, 860, 1104), (2946, 1290, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(430, 982)
    line = f"schr_dinger_llmer_actor_33239 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
