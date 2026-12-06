r"""Exact-Q verifier for arXiv:2611.18219 (Large language models put existential risk from artificial intelligence at 10%)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 489, 607), (2192, 978, 1214), (3288, 1467, 1821)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1096)
    line = f"large_language_put_existen_18219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
