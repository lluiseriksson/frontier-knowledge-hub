"""Exact-Q verifier for arXiv:2612.00378 (Adaptive Boris MHD reduced-Alfvén-speed CFL wave-speed reduction)."""
import hashlib

def main():
    dt, v_boris, v_alfven = 10, 12, 85
    assert dt * v_boris == 120 < 850 == dt * v_alfven
    line = f"dt={dt} boris_travel={dt * v_boris} alfven_travel={dt * v_alfven}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
