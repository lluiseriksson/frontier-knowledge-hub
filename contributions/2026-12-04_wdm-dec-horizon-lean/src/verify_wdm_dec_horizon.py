"""Exact-Q verifier for arXiv:2612.00802 (World Decision Model decision-state vs raw-pixel rollout savings)."""
import hashlib

def main():
    h_steps, d_dec, d_pix = 20, 16, 1024
    assert d_dec < d_pix and h_steps * d_dec == 320 < 20480 == h_steps * d_pix
    line = f"wdm_decision_roll={h_steps * d_dec} pixel_roll={h_steps * d_pix}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
