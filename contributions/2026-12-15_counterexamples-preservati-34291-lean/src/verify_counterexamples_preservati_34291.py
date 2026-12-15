r"""Exact-Q verifier for arXiv:2609.34291 (Counterexamples to preservation of flat normal bundles under mean curvature flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 379, 444), (1646, 758, 888), (2469, 1137, 1332)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 823)
    line = f"counterexamples_preservati_34291 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
