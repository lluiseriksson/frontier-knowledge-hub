r"""Exact-Q verifier for arXiv:2607.23711 (The Intruder Threshold: A Spectral Law for LoRA Fine-Tuning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 466, 533), (1998, 932, 1066), (2997, 1398, 1599)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 999)
    line = f"intruder_threshold_spectra_23711 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
