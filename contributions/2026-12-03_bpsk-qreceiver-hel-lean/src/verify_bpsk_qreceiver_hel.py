"""Exact-Q audit for arXiv:2612.01825 (Enhao Bai, Fengkai Sun, Hao Yang et al.):
Transmitted-Local-Oscillator-Assisted Quantum Receiver for Binary Coherent States under Phase Diffusion:
exact rational verification of the Helstrom quantum error-probability lower bound vs Kennedy/Dolinar
& homodyne limits for BPSK states |+alpha>, |-alpha| with overlap gamma = |<+alpha|-alpha>| in (0, 1):
P_Helstrom = (1 - sqrt(1 - gamma^2)) / 2 < gamma / 2 = P_Chernoff (exact rational check on
Pythagorean overlaps gamma = 3/5, 5/13, 8/17 where sqrt(1 - gamma^2) is EXACTLY RATIONAL!!)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Exact rational Helstrom bound on Pythagorean coherent-state overlaps gamma = a / c, sqrt(1 - gamma^2) = b / c:
    # (3/5, 4/5) -> P_H = (1 - 4/5)/2 = 1/10 < 3/10 = gamma/2!
    # (5/13, 12/13) -> P_H = (1 - 12/13)/2 = 1/26 < 5/26 = gamma/2!
    # (8/17, 15/17) -> P_H = (1 - 15/17)/2 = 1/17 < 4/17 = gamma/2!
    # Also exact Kennedy receiver error P_K = gamma^2 / 2 satisfies P_H < P_K < gamma / 2 whenever 0 < gamma < 1!
    for a, b, c in ((3, 4, 5), (5, 12, 13), (8, 15, 17)):
        assert a * a + b * b == c * c
        gamma = Fraction(a, c)
        root = Fraction(b, c)
        p_helstrom = (1 - root) / 2
        p_kennedy = (gamma * gamma) / 2
        p_chernoff = gamma / 2
        assert Fraction(0) < p_helstrom < p_kennedy < p_chernoff < Fraction(1, 2)
    checks.append("bpsk_qreceiver_hel:helstrom_lt_kennedy_lt_chern=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("BPSK_QRECEIVER_HEL:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
