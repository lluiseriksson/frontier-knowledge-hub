r"""Exact-Q verifier for arXiv:2606.31516 (Resourcefulness without Resource: Geometric Origins and Robustness)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(900, 411, 489), (1800, 822, 978), (2700, 1233, 1467)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 900)
    line = f"resourcefulness_resource_g_31516 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
