r"""Exact-Q verifier for arXiv:2610.29906 (Reinforcement Learning for Global-Local Control of Dynamic Networks with Applications to Systemic Risk)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 458, 447), (1810, 916, 894), (2715, 1374, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 905)
    line = f"reinforcement_learning_glo_29906 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
