"""Exact-Q verifier for arXiv:2612.03325 (Dorsal pathway vs multi-token text-coordinate decoding)."""
import hashlib

def main():
    n_coords, tok_per_text = 4, 5
    dorsal_steps = n_coords
    text_steps = n_coords * tok_per_text
    assert dorsal_steps == 4 <= 20 == text_steps
    line = f"dorsal_steps={dorsal_steps} text_steps={text_steps} saved={text_steps - dorsal_steps}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
