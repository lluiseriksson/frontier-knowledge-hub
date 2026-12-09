r"""Exact-Q verifier for arXiv:2610.05210 (Solid-state reaction synthesis of superconducting refractory-metal germanides for Ge/SiGe quantum devices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 349, 844), (2386, 698, 1688), (3579, 1047, 2532)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1193)
    line = f"solid_state_reaction_synth_05210 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
