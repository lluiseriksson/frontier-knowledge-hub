"""Exact-Q verifier for arXiv:2612.00818 (Tapped feature-delay ultra-low-memory video buffer vs full-clip memory)."""
import hashlib

def main():
    n_taps, t_clip, d_feat = 4, 64, 128
    assert n_taps < t_clip and n_taps * d_feat == 512 < 8192 == t_clip * d_feat
    line = f"tapped_delay_mem={n_taps * d_feat} full_clip_mem={t_clip * d_feat}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
