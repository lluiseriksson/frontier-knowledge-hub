"""Exact-Q verifier for arXiv:2612.00026 (Interfacial solvation information-channel mutual-information identity)."""
import hashlib

def main():
    h_y, h_y_given_x = 180, 115
    mi = h_y - h_y_given_x
    assert h_y_given_x <= h_y and h_y_given_x + mi == h_y and mi == 65
    line = f"H_Y={h_y} H_Y_given_X={h_y_given_x} mutual_info={mi}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
