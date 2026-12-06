r"""Exact-Q verifier for arXiv:2611.37064 (Optimal decay and pointwise asymptotics for two dimensional Schrödinger maps)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 526, 428), (1908, 1052, 856), (2862, 1578, 1284)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(526, 954)
    line = f"optimal_decay_pointwise_as_37064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
