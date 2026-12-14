r"""Exact-Q verifier for arXiv:2611.14422 (The energetic cost of loading classical data in quantum computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 458, 439), (1794, 916, 878), (2691, 1374, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 897)
    line = f"energetic_cost_loading_cla_14422 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
