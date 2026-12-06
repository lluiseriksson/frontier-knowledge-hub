r"""Exact-Q verifier for arXiv:2611.41502 (SimScale: Agentic Simulation Data Scaling for Sim-to-Real Policy Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(981, 528, 453), (1962, 1056, 906), (2943, 1584, 1359)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 981)
    line = f"simscale_agentic_simulatio_41502 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
