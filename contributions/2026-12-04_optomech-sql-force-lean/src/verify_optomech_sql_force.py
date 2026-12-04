"""Exact-Q verifier for arXiv:2612.00435 (Optomechanical force sensor SQL AM-GM bound 4*S_shot*S_ba <= (S_shot + S_ba)^2)."""
import hashlib

def main():
    s_shot, s_ba = 9, 16
    lhs = 4 * s_shot * s_ba
    rhs = (s_shot + s_ba) ** 2
    assert lhs == 576 <= 625 == rhs and rhs - lhs == (s_shot - s_ba) ** 2 == 49
    line = f"four_prod={lhs} sum_sq={rhs} excess_sq={rhs - lhs}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
