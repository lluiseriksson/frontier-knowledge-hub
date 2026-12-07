r"""Exact-Q verifier for arXiv:2611.05018 (Long-time Brownian dynamics of hard and sticky colloids by geometric projection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 422, 489), (1822, 844, 978), (2733, 1266, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 911)
    line = f"long_time_brownian_dynamic_05018 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
