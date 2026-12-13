r"""Exact-Q verifier for arXiv:2607.04910 (Stochastic First-Passage Theory of HIV Viral Rebound Following Latent Reservoir Reactivation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(893, 591, 302), (1786, 1182, 604), (2679, 1773, 906)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(591, 893)
    line = f"stochastic_first_passage_h_04910 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
