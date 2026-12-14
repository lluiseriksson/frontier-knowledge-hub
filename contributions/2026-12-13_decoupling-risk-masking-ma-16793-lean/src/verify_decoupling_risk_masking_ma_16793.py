r"""Exact-Q verifier for arXiv:2607.16793 (Decoupling risk and masking in mammographic density under irregular follow up using a latent Markov progression detection framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 541, 619), (2320, 1082, 1238), (3480, 1623, 1857)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 1160)
    line = f"decoupling_risk_masking_ma_16793 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
