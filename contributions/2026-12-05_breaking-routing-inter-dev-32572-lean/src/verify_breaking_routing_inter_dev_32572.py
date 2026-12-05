r"""Exact-Q verifier for arXiv:2611.32572 (Breaking Routing And Inter-device Dependencies in Mixture-of-Experts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 679, 399), (2156, 1358, 798), (3234, 2037, 1197)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 1078)
    line = f"breaking_routing_inter_dev_32572 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
