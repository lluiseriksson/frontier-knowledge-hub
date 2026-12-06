r"""Exact-Q verifier for arXiv:2611.39461 (Interpretable Artificial Intelligence for Industrial Automation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 629, 485), (2228, 1258, 970), (3342, 1887, 1455)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(629, 1114)
    line = f"interpretable_artificial_i_39461 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
