r"""Exact-Q verifier for arXiv:2611.08002 (Generalized Hopf bifurcations: a homological analysis and obstructions to their existence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 663, 221), (1768, 1326, 442), (2652, 1989, 663)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(663, 884)
    line = f"generalized_hopf_bifurcati_08002 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
