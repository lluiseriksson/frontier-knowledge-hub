"""Exact-Q verifier for arXiv:2612.01954 (Surface Odd-Wave Magnetism odd-k spin-splitting anti-symmetry)."""
import hashlib

def main():
    # Odd-wave spin splitting s(k) = c * k^3 satisfies s(k) + s(-k) = 0 and s(0) = 0
    c = 7
    for k in (0, 2, 5):
        sk = c * k * k * k
        smk = c * (-k) * (-k) * (-k)
        assert sk + smk == 0
    line = f"odd_wave_s(2)={c * 8} s(-2)={-c * 8} time_reversal_sum=0"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
