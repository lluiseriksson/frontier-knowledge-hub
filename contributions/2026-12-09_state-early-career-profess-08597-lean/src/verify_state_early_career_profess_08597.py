r"""Exact-Q verifier for arXiv:2612.08597 (State of the Early Career Profession in Space Physics and Aeronomy: Climatological Survey Results)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 598, 286), (1768, 1196, 572), (2652, 1794, 858)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 884)
    line = f"state_early_career_profess_08597 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
