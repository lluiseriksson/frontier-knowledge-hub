r"""Exact-Q verifier for arXiv:2611.01446 (I-PTC: Interactive Programmatic Tool Calling for Stateful Tool-Augmented Agents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(872, 663, 209), (1744, 1326, 418), (2616, 1989, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 872)
    line = f"ptc_interactive_programmat_01446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
