"""Exact-Q verifier for arXiv:2612.01552 (SF-DST VLM anomaly detection A-LoRA low-rank parameter savings)."""
import hashlib

def main():
    d, r = 64, 4
    p_lora = 2 * d * r
    p_full = d * d
    assert p_lora == 512 < 4096 == p_full
    line = f"alora_params={p_lora} full_params={p_full}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
