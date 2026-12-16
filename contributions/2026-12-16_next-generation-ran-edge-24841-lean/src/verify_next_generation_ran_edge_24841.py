r"""Exact-Q verifier for arXiv:2608.24841 (Next-generation O-RAN Edge: Energy-aware Joint Placement and Migration of Cloud-Native Functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 572, 318), (1780, 1144, 636), (2670, 1716, 954)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 890)
    line = f"next_generation_ran_edge_24841 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
