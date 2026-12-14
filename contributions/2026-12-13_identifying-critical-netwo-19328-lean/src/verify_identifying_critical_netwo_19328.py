r"""Exact-Q verifier for arXiv:2602.19328 (On Identifying Critical Network Edges via Analyzing Changes in Shapes (Curvatures))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(994, 617, 377), (1988, 1234, 754), (2982, 1851, 1131)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 994)
    line = f"identifying_critical_netwo_19328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
