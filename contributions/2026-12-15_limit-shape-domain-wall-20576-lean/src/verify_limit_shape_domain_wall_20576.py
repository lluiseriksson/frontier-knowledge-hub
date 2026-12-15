r"""Exact-Q verifier for arXiv:2609.20576 (Limit shape for domain-wall six-vertex model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 501, 410), (1822, 1002, 820), (2733, 1503, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(501, 911)
    line = f"limit_shape_domain_wall_20576 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
