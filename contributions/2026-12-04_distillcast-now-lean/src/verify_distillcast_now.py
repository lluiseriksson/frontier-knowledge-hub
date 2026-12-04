"""Exact-Q verifier for arXiv:2612.05292 (DistillCast precipitation nowcasting Critical Success Index CSI <= 1 bound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(40, 10, 15), (60, 12, 8), (35, 15, 20), (50, 0, 10)]
    for hits, misses, f_alarm in cases:
        den = hits + misses + f_alarm
        assert den > 0 and hits <= den
        csi = Fraction(hits, den)
        assert 0 <= csi <= 1
    r = Fraction(40, 65)
    line = f"distillcast_now cases={len(cases)} csi0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
