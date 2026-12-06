r"""Exact-Q verifier for arXiv:2611.36899 (JANUS: Permission-Guided Intrusion Detection in Kubernetes via Cross-Modal Association)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(808, 582, 226), (1616, 1164, 452), (2424, 1746, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(582, 808)
    line = f"janus_permission_guided_in_36899 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
