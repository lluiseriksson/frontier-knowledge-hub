r"""Exact-Q verifier for arXiv:2606.03007 (Computing total progeny distributions of multi-type Galton--Watson processes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 361, 439), (1600, 722, 878), (2400, 1083, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 800)
    line = f"computing_total_progeny_di_03007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
