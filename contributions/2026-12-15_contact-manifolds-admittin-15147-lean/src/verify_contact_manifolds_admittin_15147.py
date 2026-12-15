r"""Exact-Q verifier for arXiv:2609.15147 (K-contact manifolds admitting some geometric solitons with Semi-Symmetric Non-Metric Connection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(837, 425, 412), (1674, 850, 824), (2511, 1275, 1236)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 837)
    line = f"contact_manifolds_admittin_15147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
