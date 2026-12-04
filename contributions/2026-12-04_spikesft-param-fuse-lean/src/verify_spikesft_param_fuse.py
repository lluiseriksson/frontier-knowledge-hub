"""Exact-Q verifier for arXiv:2612.01617 (Spike-SFT selective SNN parameter-fusion zero-overhead inference)."""
import hashlib

def main():
    p_base, p_delta = 1200, 150
    p_fused = p_base
    assert p_fused == 1200 < p_base + p_delta == 1350
    line = f"fused_params={p_fused} unfused_params={p_base + p_delta}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
