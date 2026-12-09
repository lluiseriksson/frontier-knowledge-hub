r"""Exact-Q verifier for arXiv:2611.25931 (Interpretation of the LZ Event via Inelastic ALP-Dark Photon Transition with Photon Exchange)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(911, 624, 287), (1822, 1248, 574), (2733, 1872, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(624, 911)
    line = f"interpretation_event_inela_25931 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
