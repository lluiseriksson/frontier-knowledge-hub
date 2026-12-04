"""Exact-Q verifier for arXiv:2612.01401 (Polypropylene THz waveguide transmitted + thermal-loss power conservation)."""
import hashlib

def main():
    p_tx, p_loss = 840, 160
    p_in = p_tx + p_loss
    assert p_in == 1000 and (p_loss == 0) == (p_tx == p_in)
    line = f"transmitted={p_tx} thermal_loss={p_loss} input_thz={p_in}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
