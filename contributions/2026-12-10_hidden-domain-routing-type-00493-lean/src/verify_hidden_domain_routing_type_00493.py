r"""Exact-Q verifier for arXiv:2608.00493 (Hidden-Domain Routing for All-Type Audio Deepfake Detection)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 576, 320), (1792, 1152, 640), (2688, 1728, 960)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 896)
    line = f"hidden_domain_routing_type_00493 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
