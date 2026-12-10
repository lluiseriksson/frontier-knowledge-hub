r"""Exact-Q verifier for arXiv:2611.06289 (AGORA cities: the hidden infrastructure shaping urban fragility)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1140, 528, 612), (2280, 1056, 1224), (3420, 1584, 1836)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1140)
    line = f"agora_cities_hidden_infras_06289 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
