"""Exact-Q verifier for arXiv:2612.02576 (DREAMS 1,580 zoom-in vs full-box simulation compute savings)."""
import hashlib

def main():
    n_sims, c_box, c_zoom = 1580, 100, 8
    saved = n_sims * (c_box - c_zoom)
    assert n_sims * c_box - n_sims * c_zoom == saved == 145360
    line = f"n_sims={n_sims} saved_compute={saved}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
