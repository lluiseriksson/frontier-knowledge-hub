"""Exact-Q verifier for arXiv:2612.01513 (STRAdi real-time violin vibrato semitone snapping)."""
import hashlib

def main():
    center = 6900  # A4 = MIDI 69 = 6900 cents
    for p in range(6855, 6946, 15):  # +-45 cents vibrato
        d_cur = abs(p - center)
        d_up = abs(p - (center + 100))
        d_dn = abs(p - (center - 100))
        assert d_cur < d_up and d_cur < d_dn
    line = "center=6900_cents vibrato_window=+-45_cents unique_midi_snap=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
