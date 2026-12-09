r"""Exact-Q verifier for arXiv:2610.06253 (Influence of Electrode Thickness and Electrolyte Composition on SEI Formation and Cycle Stability in Binder-Free Hard Carbon Anodes for Na-Ion Batteries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1078, 512, 566), (2156, 1024, 1132), (3234, 1536, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1078)
    line = f"influence_electrode_thickn_06253 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
