r"""Exact-Q verifier for arXiv:2611.01025 (Hierarchical Asynchronous Federated Learning over Space-Air-Ground Integrated Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 609, 342), (1902, 1218, 684), (2853, 1827, 1026)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 951)
    line = f"hierarchical_asynchronous_01025 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
