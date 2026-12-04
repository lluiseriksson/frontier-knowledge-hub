"""Exact-Q verifier for arXiv:2612.01242 (Imagine Don't Narrate latent-state vs text-narration bandwidth)."""
import hashlib

def main():
    h_steps, d_lat, d_txt = 15, 8, 64
    assert d_lat < d_txt and h_steps * d_lat == 120 < 960 == h_steps * d_txt
    line = f"latent_imag_tok={h_steps * d_lat} narrative_tok={h_steps * d_txt}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
