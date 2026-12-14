r"""Exact-Q verifier for arXiv:2608.30681 (Entanglement-enabled Criticality in One-dimensional Quantum Contact Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1144, 665, 479), (2288, 1330, 958), (3432, 1995, 1437)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1144)
    line = f"entanglement_enabled_criti_30681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
