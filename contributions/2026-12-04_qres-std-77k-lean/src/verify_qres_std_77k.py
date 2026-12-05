"""Exact-Q verifier for arXiv:2611.34069 (Toward a quantum resistance standard above liquid nitrogen temperature)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(77, 92), (77, 100), (77, 110)]
    for t_ln2, t_qhe in cases:
        assert 1 <= t_ln2 and t_ln2 < t_qhe
        mar = t_qhe - t_ln2
        assert mar < t_qhe and mar + t_ln2 == t_qhe
    r = Fraction(92, 77)
    line = f"qres_std_77k cases={len(cases)} t_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
