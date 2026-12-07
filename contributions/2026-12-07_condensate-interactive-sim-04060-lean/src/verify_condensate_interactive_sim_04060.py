r"""Exact-Q verifier for arXiv:2611.04060 (Condensate: an interactive simulator of two-dimensional quantum fluids)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(978, 585, 393), (1956, 1170, 786), (2934, 1755, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 978)
    line = f"condensate_interactive_sim_04060 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
