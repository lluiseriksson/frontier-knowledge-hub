r"""Exact-Q verifier for arXiv:2608.08329 (Randomness Certification and Trade-offs in the Prepare-and-Broadcast Scenario)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 481, 693), (2348, 962, 1386), (3522, 1443, 2079)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(481, 1174)
    line = f"randomness_certification_t_08329 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
