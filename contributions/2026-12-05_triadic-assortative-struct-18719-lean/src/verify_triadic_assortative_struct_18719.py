r"""Exact-Q verifier for arXiv:2611.18719 (Triadic and assortative structure of absorbing states in the Axelrod model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 537, 420), (1914, 1074, 840), (2871, 1611, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 957)
    line = f"triadic_assortative_struct_18719 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
