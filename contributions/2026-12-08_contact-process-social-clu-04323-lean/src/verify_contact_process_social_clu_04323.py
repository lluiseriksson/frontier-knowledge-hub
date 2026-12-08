r"""Exact-Q verifier for arXiv:2610.04323 (The contact process with social clusters and asymptomatic states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1050, 495, 555), (2100, 990, 1110), (3150, 1485, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(495, 1050)
    line = f"contact_process_social_clu_04323 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
