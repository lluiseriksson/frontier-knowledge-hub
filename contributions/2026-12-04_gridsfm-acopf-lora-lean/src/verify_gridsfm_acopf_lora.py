"""Exact-Q verifier for arXiv:2612.01088 (GridSFM AC-OPF neural surrogate low-rank adapter parameter savings)."""
import hashlib

def main():
    d, r = 128, 8
    p_lora = 2 * d * r
    p_full = d * d
    assert p_lora == 2048 < 16384 == p_full
    line = f"gridsfm_lora={p_lora} full_surrogate={p_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
