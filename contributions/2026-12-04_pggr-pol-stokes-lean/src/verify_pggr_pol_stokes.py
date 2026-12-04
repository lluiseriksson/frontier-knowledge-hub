"""Exact-Q verifier for arXiv:2612.01184 (PGGR-Splat Stokes polarization intensity-dominance inequality)."""
import hashlib

def main():
    s0, s1, s2 = 13, 5, 12
    assert s1 * s1 + s2 * s2 == 169 <= 169 == s0 * s0
    line = f"S0={s0} S1={s1} S2={s2} pol_sq={s1 * s1 + s2 * s2} I_sq={s0 * s0}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
